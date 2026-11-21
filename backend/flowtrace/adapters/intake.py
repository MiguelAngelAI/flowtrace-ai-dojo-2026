"""Bounded flowtrace-v1 parsing, redaction and normalization; never persists raw bytes."""
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import re
from pydantic import ValidationError
from flowtrace.adapters.evidence import canonical, digest, identifier, parse_json, pointer, JsonDocument, InputError
from flowtrace.adapters.openapi import prepare_contract, ContractError, unsupported_keywords
from flowtrace.adapters.redaction import redact, text, POLICY, contract_annotation
from flowtrace.adapters.sqlite import utcnow
from flowtrace.domain.intake import IntakeError, MappedRecord, Workflow

MAX_BYTES = 10 * 1024 * 1024
MAX_RECORD = 256 * 1024
MAX_RECORDS = 5000
METHODS = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}


def normalize_record(data, redacted_paths, example=False):
    if not isinstance(data, dict) or not set(data).intersection(MappedRecord.model_fields):
        raise InputError("Unrecognized record")
    value = deepcopy(data)
    if example:
        value["event_type"] = "example"
    for direction in ("request", "response"):
        message = (value.get("http") or {}).get(direction) if isinstance(value.get("http"), dict) else None
        if not isinstance(message, dict):
            continue
        for field in ("body", "headers", "query"):
            capture = message.get(field)
            prefix = f"/http/{direction}/{field}/value"
            hidden = [p[len(prefix):] for p in redacted_paths if p == prefix or p.startswith(prefix + "/")]
            if isinstance(capture, dict) and hidden:
                capture["state"] = "redacted"
                capture.pop("value", None)
                capture["redacted_paths"] = sorted(set(capture.get("redacted_paths", []) + hidden))
    # A redacted identity/time is unavailable, never a replacement correlation value.
    for key in ("timestamp", "trace_id", "span_id", "parent_span_id", "request_id", "parent_request_id"):
        if "/" + key in redacted_paths:
            value[key] = None
    if isinstance(value.get("http"), dict):
        path = value["http"].get("path")
        if isinstance(path, str):
            if not path.startswith("/") or path.startswith("//") or "#" in path:
                raise InputError("Expected service-relative path")
            value["http"]["path"] = path.split("?", 1)[0]
        if "/http/path" in redacted_paths:
            value["http"]["path"] = None
    record = MappedRecord.model_validate_json(canonical(value))
    if record.event_type in ("request", "response") and record.event_type != record.direction:
        raise InputError("Conflicting direction")
    result = record.model_dump(mode="json")
    raw_time = record.timestamp
    quality = "missing" if raw_time is None else "invalid"
    normalized = None
    if raw_time:
        try:
            dt = datetime.fromisoformat(raw_time.replace("Z", "+00:00"))
            if dt.tzinfo is not None:
                normalized, quality = dt.astimezone(timezone.utc).isoformat(), "exact"
        except ValueError:
            pass
    result.update(timestamp=normalized, timestamp_raw=raw_time, timestamp_quality=quality,
                  quality_flags=[] if quality == "exact" else [quality + "_timestamp"])
    for key in ("trace_id", "span_id", "parent_span_id", "request_id", "parent_request_id"):
        val = result[key]
        if val is not None and (not val.strip() or set(val.strip()) == {"0"}):
            result[key] = None
            result["quality_flags"].append("invalid_" + key)
    return result


def prepare_source(case_id, entry, filename, raw):
    if not isinstance(raw, bytes) or len(raw) > MAX_BYTES:
        raise IntakeError("LIMIT_EXCEEDED", 413)
    if not filename or len(filename) > 200 or any(c in filename for c in "/\\:\x00") or filename in (".", ".."):
        raise IntakeError()
    if any(text(x) != x for x in (entry.service, entry.environment, entry.api_version) if x):
        raise IntakeError()
    original_hash = hashlib.sha256(raw).hexdigest()
    identity = entry.model_dump(mode="json", exclude={"upload_id"})
    source_id = identifier(case_id, filename, original_hash, identity, POLICY)
    source = dict(id=source_id, investigation_id=case_id, kind=entry.kind, display_name=text(filename),
                  original_sha256=original_hash, mapping_version="flowtrace-v1", redaction_policy_version=POLICY,
                  configured_redact_pointers=list(entry.redact_pointers),
                  service=entry.service, environment=entry.environment, api_version=entry.api_version,
                  imported_at=utcnow(), events=[], operations=[], diagnostics=[], redacted_paths=[])
    records = []
    try:
        redact(None, entry.redact_pointers)
        if entry.kind == "events_jsonl":
            lines = raw.split(b"\n")
            if lines and lines[-1] == b"":
                lines.pop()
            if len(lines) > MAX_RECORDS:
                raise IntakeError("LIMIT_EXCEEDED", 413)
            sanitized = {"lines": {}}
            for number, line in enumerate(lines, 1):
                loc = f"/lines/{number}"
                if len(line) > MAX_RECORD:
                    raise IntakeError("LIMIT_EXCEEDED", 413)
                try:
                    record = parse_json(line)
                    clean, paths = redact(record, entry.redact_pointers)
                    mapped = normalize_record(clean, paths)
                    sanitized["lines"][str(number)] = clean
                    records.append((loc, mapped))
                    source["redacted_paths"].extend(loc + p for p in paths)
                except (InputError, ValidationError, ValueError, TypeError):
                    source["diagnostics"].append(dict(locator=loc, line=number, code="INVALID_RECORD"))
        else:
            data = parse_json(raw)
            if entry.kind in ("events_json", "http_example_json"):
                if entry.kind == "http_example_json":
                    if not isinstance(data, dict):
                        raise InputError("Expected example object")
                    data = [data]
                if not isinstance(data, list):
                    raise InputError("Expected event array")
                if len(data) > MAX_RECORDS:
                    raise IntakeError("LIMIT_EXCEEDED", 413)
                sanitized = []
                for index, record in enumerate(data):
                    loc = "" if entry.kind == "http_example_json" else f"/{index}"
                    try:
                        # Pointers are record-relative in both event formats.
                        clean, paths = redact(record, entry.redact_pointers)
                        mapped = normalize_record(clean, paths, entry.kind == "http_example_json")
                        sanitized.append(clean)
                        records.append((loc, mapped))
                        source["redacted_paths"].extend(loc + p for p in paths)
                    except (InputError, ValidationError, ValueError, TypeError):
                        sanitized.append(None)
                        source["diagnostics"].append(dict(locator=loc, code="INVALID_RECORD"))
                if entry.kind == "http_example_json":
                    sanitized = sanitized[0]
            elif entry.kind == "openapi_json":
                if not entry.service or not entry.environment or not entry.api_version:
                    raise IntakeError("INVALID_CONTRACT", 422)
                # Validate raw structure/reference safety, then independently validate sanitized structure.
                doc = JsonDocument(raw, source_id, case_id, 1, entry.service, entry.environment)
                prepare_contract(doc)
                sanitized, paths = redact(data, entry.redact_pointers, contract=True)
                # Never silently alter a contract assertion through redaction.
                # Annotation/example redaction is safe; hidden constraints are rejected.
                for loc in paths:
                    if not contract_annotation(data, loc):
                        raise IntakeError("INVALID_CONTRACT", 422)
                source["redacted_paths"] = paths
                doc = JsonDocument(canonical(sanitized), source_id, case_id, 1, entry.service, entry.environment)
                prepared = prepare_contract(doc)
                for path, item in sorted(prepared.document.get("paths", {}).items()):
                    for method, operation in sorted(item.items()):
                        if method not in METHODS:
                            continue
                        origin = prepared.origins.get(("paths", path, method), pointer(("paths", path, method)))
                        unsupported = []
                        containers = [("requestBody", operation.get("requestBody", {}))]
                        containers.extend(("responses/" + status, response) for status, response in operation.get("responses", {}).items())
                        for label, container in containers:
                            for media, media_data in container.get("content", {}).items():
                                schema = media_data.get("schema")
                                if schema is not None:
                                    unsupported.extend(pointer((label, "content", media, "schema") + p) for p in unsupported_keywords(schema, prepared.dialect))
                        source["operations"].append(dict(method=method.upper(), path_template=path,
                            operation=operation, locator=origin, coverage="body_profile_only",
                            unsupported_schema_keywords=unsupported,
                            warnings=["Parameters, security and execution are not evaluated."]))
            else:
                sanitized, paths = redact(data, entry.redact_pointers)
                Workflow.model_validate_json(canonical(sanitized))
                source["redacted_paths"] = paths
    except IntakeError:
        raise
    except (ContractError, InputError, ValidationError, ValueError, TypeError, RecursionError):
        raise IntakeError("INVALID_CONTRACT" if entry.kind == "openapi_json" else "INVALID_INPUT",
                          422 if entry.kind == "openapi_json" else 400) from None
    source["data"] = sanitized
    source["sanitized_sha256"] = hashlib.sha256(canonical(sanitized)).hexdigest()
    source["accepted"] = len(records) if entry.kind in ("events_json", "events_jsonl", "http_example_json") else 1
    source["rejected"] = len(source["diagnostics"])
    for loc, mapped in records:
        if not entry.service or not entry.environment:
            mapped["quality_flags"].append("unbound_service")
        source["events"].append(dict(id=identifier(case_id, source_id, loc), locator=loc, **mapped))
    return source
