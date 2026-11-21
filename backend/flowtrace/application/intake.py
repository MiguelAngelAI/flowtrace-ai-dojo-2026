"""Case/revision-scoped intake and retrieval shared by future transports."""
from dataclasses import dataclass
from flowtrace.adapters.evidence import canonical, digest, identifier, pointer, resolve
from flowtrace.adapters.intake import prepare_source, MAX_BYTES, MAX_RECORDS
from flowtrace.domain.intake import IntakeError, ImportManifest, StoredEvent
from flowtrace.domain.models import EvidenceRef


@dataclass(frozen=True)
class PersistedDocument:
    """T01 document interface with projection bytes but original persisted locators.

    Used only by explicit single-operation callers; does not correlate or execute.
    """
    raw: bytes
    source: dict
    investigation_id: str
    revision: int
    prefix: str = ""

    @property
    def source_id(self):
        return self.source["id"]

    @property
    def sha256(self):
        return self.source["sanitized_sha256"]

    @property
    def data(self):
        from flowtrace.adapters.evidence import parse_json
        return parse_json(self.raw)

    @property
    def service(self):
        return self.source["service"] or "unknown"

    @property
    def environment(self):
        return self.source["environment"] or "unknown"

    def evidence(self, location="", availability="complete"):
        # Persisted redaction metadata determines availability, not a caller assertion.
        return reference(self.investigation_id, self.revision, self.source, self.prefix + location)


def binding(source):
    return (source["service"], source["environment"], source["api_version"])


def availability(source, loc):
    hidden = source["redacted_paths"]
    if any(p == loc or loc.startswith(p + "/") for p in hidden):
        return "redacted"
    if any(p.startswith(loc + "/") for p in hidden):
        return "partial"
    return "complete"


def reference(case_id, revision, source, loc):
    state = availability(source, loc)
    return EvidenceRef(evidence_id=identifier(case_id, revision, source["id"], source["sanitized_sha256"], loc, state),
        investigation_id=case_id, revision=revision, source_id=source["id"], source_sha256=source["sanitized_sha256"],
        locator=loc, excerpt_sha256=digest(resolve(source["data"], loc)), availability=state)


class IntakeService:
    def __init__(self, store):
        self.store = store

    def import_files(self, case_id, manifest: ImportManifest, uploads):
        # Verify existence before processing untrusted uploads; recheck revision under writer lock.
        self.store.read(case_id)
        if set(uploads) != {x.upload_id for x in manifest.files}:
            raise IntakeError()
        if sum(len(raw) for _, raw in uploads.values()) > MAX_BYTES:
            raise IntakeError("LIMIT_EXCEEDED", 413)
        prepared = [prepare_source(case_id, e, *uploads[e.upload_id]) for e in manifest.files]
        if sum(s["accepted"] + s["rejected"] for s in prepared if s["kind"].startswith("events_")) > MAX_RECORDS:
            raise IntakeError("LIMIT_EXCEEDED", 413)
        upload_sources = {e.upload_id: s["id"] for e, s in zip(manifest.files, prepared)}
        with self.store.connection(write=True) as db:
            meta, snapshot = self.store.read(case_id, db=db)
            if meta["revision"] != manifest.base_revision:
                raise IntakeError("REVISION_CONFLICT", 409)
            previous = canonical(snapshot)
            sources = {s["id"]: s for s in snapshot["sources"]}
            for source in prepared:
                if source["id"] not in sources:
                    source["revision_added"] = meta["revision"] + 1
                    sources[source["id"]] = source
            if sum(len(s["events"]) for s in sources.values()) > MAX_RECORDS or len(sources) > 100:
                raise IntakeError("LIMIT_EXCEEDED", 413)
            candidates = {}
            for s in sources.values():
                if s["kind"] == "openapi_json":
                    candidates.setdefault(binding(s), []).append(s["id"])
            choices = {tuple(c["binding"]): c for c in snapshot["selections"] if c["mode"] == "explicit"}
            for selection in manifest.contract_selections:
                key = (selection.service, selection.environment, selection.api_version)
                source_id = selection.source_id or upload_sources.get(selection.upload_id)
                if source_id not in candidates.get(key, []):
                    raise IntakeError("INVALID_SELECTION", 422)
                choices[key] = dict(binding=list(key), source_id=source_id, mode="explicit")
            for key, ids in candidates.items():
                if key not in choices:
                    choices[key] = dict(binding=list(key), source_id=ids[0] if len(ids) == 1 else None,
                                        mode="automatic" if len(ids) == 1 else "unresolved")
            snapshot = dict(sources=sorted(sources.values(), key=lambda s: s["id"]),
                            selections=[choices[k] for k in sorted(choices)])
            if len(canonical(snapshot)) > 32 * 1024 * 1024:
                raise IntakeError("LIMIT_EXCEEDED", 413)
            changed = previous != canonical(snapshot)
            revision = meta["revision"] + int(changed)
            if changed:
                self.store.write_snapshot(db, case_id, revision, snapshot)
        return dict(investigation_id=case_id, revision=revision, idempotent=not changed,
                    accepted=sum(s["accepted"] for s in prepared), rejected=sum(s["rejected"] for s in prepared),
                    sources=[self.source_metadata(sources[s["id"]]) for s in prepared], selections=snapshot["selections"],
                    warnings=["Import counts describe supplied records; repeated sources add no events."], truncated=False)

    @staticmethod
    def source_metadata(source):
        return {k: v for k, v in source.items() if k not in ("data", "events", "operations")}

    def get_case(self, case_id, revision=None):
        meta, snapshot = self.store.read(case_id, revision)
        return dict(investigation_id=case_id, **meta, sources=[self.source_metadata(s) for s in snapshot["sources"]],
                    selections=snapshot["selections"], event_count=sum(len(s["events"]) for s in snapshot["sources"]),
                    operation_count=sum(len(s["operations"]) for s in snapshot["sources"]),
                    coverage="intake_only", warnings=["No transaction correlation or execution verification."], truncated=False)

    def events(self, case_id, revision):
        _, snapshot = self.store.read(case_id, revision)
        result = []
        for source in snapshot["sources"]:
            for event in source["events"]:
                fields = {k: v for k, v in event.items() if k != "locator"}
                fields.update(investigation_id=case_id, revision=revision, service=source["service"],
                              environment=source["environment"], source_evidence=[reference(case_id, revision, source, event["locator"]).model_dump(mode="json")])
                result.append(StoredEvent.model_validate_json(canonical(fields)).model_dump(mode="json"))
        return result

    def catalog(self, case_id, revision):
        _, snapshot = self.store.read(case_id, revision)
        result = []
        for source in snapshot["sources"]:
            for operation in source["operations"]:
                result.append(dict(id=identifier(source["id"], operation["method"], operation["path_template"]),
                    source_id=source["id"], service=source["service"], environment=source["environment"],
                    api_version=source["api_version"], **operation,
                    source_evidence=reference(case_id, revision, source, operation["locator"]).model_dump(mode="json")))
        return result

    def operation_inputs(self, case_id, revision, event_id):
        """Resolve one event and its revision's unique selected contract for T01.

        No transaction analysis, finding persistence or REST analysis route in T02.
        """
        _, snapshot = self.store.read(case_id, revision)
        for source in snapshot["sources"]:
            for event in source["events"]:
                if event["id"] != event_id:
                    continue
                projection = {k: event[k] for k in ("event_type", "direction", "http")}
                if projection["event_type"] in ("log", "span"):
                    projection["event_type"] = "unknown"
                observation = PersistedDocument(canonical(projection), source, case_id, revision, event["locator"])
                choices = [s for s in snapshot["selections"] if tuple(s["binding"]) == binding(source) and s["source_id"]]
                contract = next((s for s in snapshot["sources"] if choices and s["id"] == choices[0]["source_id"]), None)
                # Missing API version/binding cannot silently pick one of several contracts.
                return observation, (PersistedDocument(canonical(contract["data"]), contract, case_id, revision) if contract else None)
        raise IntakeError("NOT_FOUND", 404)

    def evidence(self, case_id, revision, ids):
        if not 1 <= len(ids) <= 50 or len(set(ids)) != len(ids):
            raise IntakeError()
        _, snapshot = self.store.read(case_id, revision)
        wanted, found = set(ids), {}
        for source in snapshot["sources"]:
            stack = [("", source["data"])]
            while stack and wanted:
                loc, value = stack.pop()
                state = availability(source, loc)
                eid = identifier(case_id, revision, source["id"], source["sanitized_sha256"], loc, state)
                if eid in wanted:
                    ref = reference(case_id, revision, source, loc)
                    origin = {"json_pointer": loc}
                    if source["kind"] == "events_jsonl" and loc.startswith("/lines/"):
                        parts = loc.split("/", 3)
                        origin = {"line": int(parts[2]), "json_pointer": "/" + parts[3] if len(parts) == 4 else ""}
                    found[eid] = dict(reference=ref.model_dump(mode="json"), excerpt=value, origin=origin,
                        redacted_paths=source["redacted_paths"], trust="unverified_imported_evidence")
                    wanted.remove(eid)
                if isinstance(value, dict):
                    stack.extend((loc + pointer((k,)), v) for k, v in value.items())
                elif isinstance(value, list):
                    stack.extend((loc + f"/{i}", v) for i, v in enumerate(value))
        if wanted:
            raise IntakeError("NOT_FOUND", 404)
        return [found[eid] for eid in ids]
