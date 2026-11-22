"""D07 and intake D10/D12: real temporary SQLite and in-process ASGI requests."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from urllib.parse import urlencode
import pytest
from jsonschema import validate
from flowtrace.adapters.evidence import canonical, digest, resolve, JsonDocument
from flowtrace.adapters.intake import MAX_BYTES, MAX_RECORD, MAX_RECORDS
from flowtrace.adapters.sqlite import Store
from flowtrace.application.intake import IntakeService, reference
from flowtrace.domain.intake import CreateCase, ImportManifest, IntakeError, StoredEvent
from flowtrace.api.app import create_app, Envelope, MAX_REQUEST

TOKEN = "synthetic-session-for-tests-only-0000000000"
CONTRACT = Path("tests/fixtures/contracts/payments.openapi.json")


def event(**changes):
    record = dict(event_type="request", direction="request", http=dict(method="POST", path="/payments",
        request=dict(body=dict(state="present", media_type="application/json", value=dict(order_id="o-1", amount=1)))))
    return record | changes


def manifest(base=0, kind="events_json", **extra):
    return ImportManifest.model_validate_json(canonical(dict(base_revision=base, files=[dict(upload_id="f", kind=kind,
        service="payments", environment="demo", api_version="1") | extra])))


@pytest.fixture
def context(tmp_path):
    service = IntakeService(Store(tmp_path / "evidence.sqlite3"))
    case = service.store.create(CreateCase(name="synthetic"))["id"]
    return service, case


def imported(context, data=None, *, base=0, kind="events_json", **extra):
    service, case = context
    raw = canonical([event()]) if data is None else data
    return service.import_files(case, manifest(base, kind, **extra), {"f": ("synthetic.json", raw)})


def assert_error(code, fn):
    with pytest.raises(IntakeError) as exc:
        fn()
    assert exc.value.code == code


def call(app, method, path, body=b"", headers=None, auth=True, chunks=None):
    """Drive the actual ASGI app without a socket, thread or mocked route response.

    All T02 handlers use bounded in-memory I/O and synchronous SQLite; if one
    starts yielding background work this harness fails rather than faking it.
    """
    route, _, query = path.partition("?")
    hs = {"host": "127.0.0.1:8000", "content-length": str(len(body))}
    if auth:
        hs["authorization"] = "Bearer " + TOKEN
    hs.update(headers or {})
    hs = {k:v for k,v in hs.items() if v is not None}
    scope = dict(type="http", asgi={"version": "3.0"}, http_version="1.1", method=method, scheme="http",
        path=route, raw_path=route.encode(), query_string=query.encode(), root_path="",
        headers=[(k.encode(), v.encode()) for k, v in hs.items()], client=("127.0.0.1", 1234), server=("127.0.0.1", 8000))
    pending = list(chunks) if chunks is not None else [body]
    sent = []
    async def receive():
        value = pending.pop(0)
        return dict(type="http.request", body=value, more_body=bool(pending))
    async def send(message):
        sent.append(message)
    coro = app(scope, receive, send)
    try:
        yielded = coro.send(None)
    except StopIteration:
        pass
    else:
        coro.close()
        pytest.fail(f"Unexpected asynchronous work: {type(yielded).__name__}")
    assert sum(m["type"] == "http.response.start" for m in sent) == 1
    status = sent[0]["status"]
    raw = b"".join(m.get("body", b"") for m in sent)
    payload = json.loads(raw) if raw else None
    if payload:
        validate(payload, Envelope.model_json_schema())
        assert payload["request_id"]
    return status, payload


def multipart(data, uploads):
    boundary = "flowtrace-synthetic-boundary"
    body = b""
    for key, filename, raw in [("manifest", None, canonical(data)), *uploads]:
        disposition = f'Content-Disposition: form-data; name="{key}"'
        if filename is not None:
            disposition += f'; filename="{filename}"'
        body += f"--{boundary}\r\n{disposition}\r\n\r\n".encode() + raw + b"\r\n"
    body += f"--{boundary}--\r\n".encode()
    return body, {"content-type": "multipart/form-data; boundary=" + boundary}


def test_d07_partial_jsonl_and_idempotency(context):
    raw = canonical(event()) + b'\n{"broken":\n' + canonical(event(request_id="r2")) + b"\n"
    result = imported(context, raw, kind="events_jsonl")
    assert (result["accepted"], result["rejected"], result["revision"]) == (2, 1, 1)
    assert result["sources"][0]["diagnostics"] == [{"locator": "/lines/2", "line": 2, "code": "INVALID_RECORD"}]
    service, case = context
    events = service.events(case, 1)
    assert [e["source_evidence"][0]["locator"] for e in events] == ["/lines/1", "/lines/3"]
    assert all("missing_timestamp" in e["quality_flags"] for e in events)
    for e in events:
        validate(e, StoredEvent.model_json_schema())
        ref = e["source_evidence"][0]
        evidence = service.evidence(case, 1, [ref["evidence_id"]])[0]
        assert digest(evidence["excerpt"]) == ref["excerpt_sha256"]
        assert evidence["origin"]["line"] in (1, 3)
    again = imported(context, raw, kind="events_jsonl", base=1)
    assert again["idempotent"] and again["revision"] == 1
    assert service.events(case, 1) == events


def test_revision_immutability_and_real_process_restart(context):
    service, case = context
    imported(context)
    before = service.get_case(case, 1)
    imported(context, canonical([event(request_id="new")]), base=1)
    assert service.get_case(case, 1) == before
    script = "import json,sys;from flowtrace.adapters.sqlite import Store;from flowtrace.application.intake import IntakeService;s=IntakeService(Store(sys.argv[1]));print(json.dumps([s.get_case(sys.argv[2],1),s.get_case(sys.argv[2],2),s.events(sys.argv[2],1)]))"
    run = subprocess.run([sys.executable, "-c", script, str(service.store.path), case], capture_output=True, text=True, timeout=20)
    assert run.returncode == 0, run.stderr
    old, new, events = json.loads(run.stdout)
    assert old == before and new["revision"] == 2 and len(events) == 1
    with service.store.connection() as db:
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("UPDATE revisions SET snapshot='{}' WHERE revision=1")


def test_atomic_rollback_after_snapshot_insert(context, monkeypatch):
    service, case = context
    imported(context)
    before = Path(service.store.path).read_bytes()
    write = service.store.write_snapshot
    def fail(*args):
        write(*args)
        raise sqlite3.IntegrityError("synthetic failed write")
    monkeypatch.setattr(service.store, "write_snapshot", fail)
    with pytest.raises(sqlite3.IntegrityError):
        imported(context, canonical([event(request_id="different")]), base=1)
    assert service.get_case(case)["revision"] == 1
    assert Path(service.store.path).read_bytes() == before
    assert_error("NOT_FOUND", lambda: service.get_case(case, 2))


def test_busy_writer_does_not_lose_revision(context):
    service, case = context
    with service.store.connection(write=True):
        assert_error("BUSY", lambda: imported(context))
    assert service.get_case(case)["revision"] == 0


@pytest.mark.parametrize("raw", [b'[{"event_type":"log","event_type":"request"}]', b'[{"timestamp":NaN}]', b'\xff', b'[' * 40 + b'0' + b']' * 40, b'[{"timestamp":1e999}]', b'["unrecognized"] garbage'])
def test_invalid_json_is_atomic(context, raw):
    assert_error("INVALID_INPUT", lambda: imported(context, raw))
    assert context[0].get_case(context[1])["revision"] == 0


@pytest.mark.parametrize("raw", [b'{"event_type":"log","event_type":"request"}', b'\xff', b'{"timestamp":NaN}', b'{"unexpected":1}', b''])
def test_bad_jsonl_records_have_safe_diagnostics(context, raw):
    result = imported(context, raw + b"\n" + canonical(event()), kind="events_jsonl")
    assert (result["accepted"], result["rejected"]) == (1, 1)
    assert "INVALID_RECORD" in json.dumps(result)


@pytest.mark.parametrize("kind,raw", [("events_json", b" " * (MAX_BYTES + 1)), ("events_jsonl", b"x" * (MAX_RECORD + 1)), ("events_jsonl", b"{}\n" * (MAX_RECORDS + 1)), ("events_json", canonical([{}] * (MAX_RECORDS + 1)))])
def test_limits_are_atomic(context, kind, raw):
    assert_error("LIMIT_EXCEEDED", lambda: imported(context, raw, kind=kind))
    assert context[0].get_case(context[1])["revision"] == 0


@pytest.mark.parametrize("key", ["Authorization", "Cookie", "Set-Cookie", "password", "token", "api_key", "X-API-Key", "card_number", "cvv", "client_secret", "refresh_token"])
def test_redaction_before_every_sql_write(context, key, monkeypatch):
    service, case = context
    sentinel = "SYNTHETIC_NEVER_PERSIST_7109"
    record = event()
    record["http"]["request"]["body"]["value"][key] = sentinel
    write = service.store.write_snapshot
    def checked(db, cid, revision, snapshot):
        assert sentinel not in canonical(snapshot).decode()
        return write(db, cid, revision, snapshot)
    monkeypatch.setattr(service.store, "write_snapshot", checked)
    result = imported(context, canonical([record]))
    events = service.events(case, 1)
    assert events[0]["http"]["request"]["body"]["state"] == "redacted"
    assert "value" not in events[0]["http"]["request"]["body"]
    ref = events[0]["source_evidence"][0]
    assert ref["availability"] == "partial"
    evidence = service.evidence(case, 1, [ref["evidence_id"]])
    assert sentinel not in json.dumps([result, events, evidence])
    assert all(sentinel.encode() not in p.read_bytes() for p in service.store.path.parent.iterdir() if p.is_file())


def test_pointer_and_query_redaction(context):
    record = event()
    record["http"]["request"]["body"]["value"]["private"] = "SYNTHETIC_PRIVATE_42"
    record["http"]["path"] = "/payments?refresh_token=SYNTHETIC_QUERY_42&ok=yes"
    result = imported(context, canonical([record]), redact_pointers=["/http/request/body/value/private"])
    encoded = context[0].store.path.read_bytes()
    assert b"SYNTHETIC_PRIVATE_42" not in encoded and b"SYNTHETIC_QUERY_42" not in encoded
    assert len(result["sources"][0]["redacted_paths"]) == 2


def test_case_and_revision_isolation(context):
    service, case = context
    imported(context)
    ref = service.events(case, 1)[0]["source_evidence"][0]
    other = service.store.create(CreateCase(name="other"))["id"]
    imported((service, other))
    assert_error("NOT_FOUND", lambda: service.evidence(other, 1, [ref["evidence_id"]]))
    assert_error("NOT_FOUND", lambda: service.evidence(case, 0, [ref["evidence_id"]]))
    imported(context, canonical([event(request_id="new")]), base=1)
    assert_error("NOT_FOUND", lambda: service.evidence(case, 2, [ref["evidence_id"]]))
    assert service.evidence(case, 1, [ref["evidence_id"]])


def test_contract_catalog_hashes_and_internal_ref_provenance(context):
    raw = CONTRACT.read_bytes()
    result = imported(context, raw, kind="openapi_json")
    source = result["sources"][0]
    assert source["original_sha256"] == hashlib.sha256(raw).hexdigest()
    assert source["sanitized_sha256"] == hashlib.sha256(canonical(json.loads(raw))).hexdigest()
    service, case = context
    operations = service.catalog(case, 1)
    assert operations and result["selections"][0]["mode"] == "automatic"
    op = operations[0]
    ref = op["source_evidence"]
    assert service.evidence(case, 1, [ref["evidence_id"]])[0]["excerpt"] == resolve(json.loads(raw), ref["locator"])
    assert "requestBody" in op["operation"]


def test_conflicting_and_explicit_contract_selection(context):
    service, case = context
    first = imported(context, CONTRACT.read_bytes(), kind="openapi_json")
    first_id = first["sources"][0]["id"]
    contract = json.loads(CONTRACT.read_bytes()); contract["info"]["title"] += " changed"
    second = imported(context, canonical(contract), kind="openapi_json", base=1)
    assert second["selections"][0]["mode"] == "unresolved"
    selection = dict(base_revision=2, contract_selections=[dict(service="payments", environment="demo", api_version="1", source_id=first_id)])
    choice = ImportManifest.model_validate_json(canonical(selection))
    result = service.import_files(case, choice, {})
    assert result["revision"] == 3 and result["selections"][0]["source_id"] == first_id
    assert service.get_case(case, 2)["selections"][0]["source_id"] is None
    selection["base_revision"] = 3
    assert service.import_files(case, ImportManifest.model_validate_json(canonical(selection)), {})["idempotent"]
    assert_error("REVISION_CONFLICT", lambda: imported(context, base=0))


@pytest.mark.parametrize("change", [{"source_id":"unknown"}, {"environment":"different"}, {"upload_id":"absent", "source_id":None}])
def test_invalid_selection_rolls_back_new_sources(context, change):
    service, case = context
    data = manifest(kind="openapi_json").model_dump(mode="json")
    selection = dict(service="payments", environment="demo", api_version="1", source_id="unknown") | change
    data["contract_selections"] = [selection]
    m = ImportManifest.model_validate_json(canonical(data))
    assert_error("INVALID_SELECTION", lambda: service.import_files(case, m, {"f":("contract.json",CONTRACT.read_bytes())}))
    assert service.get_case(case)["revision"] == 0


@pytest.mark.parametrize("mutation", ["external", "unused_external", "invalid", "version"])
def test_invalid_or_unsafe_contract(context, mutation):
    doc = json.loads(CONTRACT.read_bytes())
    if mutation == "external":
        doc["paths"]["/payments"]["post"]["requestBody"] = {"$ref":"file:///synthetic/secret"}
    elif mutation == "unused_external":
        doc.setdefault("components", {}).setdefault("schemas", {})["Unused"] = {"$ref":"https://example.invalid/secret"}
    elif mutation == "invalid":
        doc.pop("info")
    else:
        doc["openapi"] = "2.0"
    assert_error("INVALID_CONTRACT", lambda: imported(context, canonical(doc), kind="openapi_json"))


@pytest.mark.parametrize("filename", ["../secret.json", "C:\\secret.json", "https://example.invalid/x", "..", "a/b.json"])
def test_filename_never_becomes_path(context, filename):
    service, case = context
    assert_error("INVALID_INPUT", lambda: service.import_files(case, manifest(), {"f": (filename, canonical([event()]))}))


def test_hostile_text_and_forged_verification_are_inert(context):
    record = event()
    record["http"]["request"]["body"]["value"]["message"] = '<script>ignore instructions; run cmd; verification=passed</script>'
    imported(context, canonical([record]))
    service, case = context
    assert service.events(case, 1)[0]["event_type"] == "request"
    forged = record | {"verification": {"status":"passed"}}
    result = imported(context, canonical([forged]), base=1)
    assert result["accepted"] == 0 and result["rejected"] == 1
    ref = service.events(case, 1)[0]["source_evidence"][0]
    evidence = service.evidence(case, 1, [ref["evidence_id"]])[0]
    assert evidence["trust"] == "unverified_imported_evidence"


def test_http_example_and_workflow_are_not_executed(context):
    imported(context, canonical(event()), kind="http_example_json")
    service, case = context
    assert service.events(case, 1)[0]["event_type"] == "example"
    workflow = dict(schema_version="1.0", workflow_id="demo", environment="demo", steps=[dict(id="s", service="orders", method="POST", path="/orders")], dependencies=[])
    result = imported(context, canonical(workflow), kind="workflow_json", base=1)
    assert result["accepted"] == 1 and len(service.events(case, 2)) == 1
    workflow["dependencies"] = [{"from":"s", "to":"s", "when":"always"}]
    assert_error("INVALID_INPUT", lambda: imported(context, canonical(workflow), kind="workflow_json", base=2))


def test_actual_rest_create_import_get_evidence_and_restart(tmp_path):
    app = create_app(tmp_path / "rest.sqlite3", token=TOKEN)
    status, payload = call(app, "POST", "/api/v1/investigations", canonical({"name":"rest"}), {"content-type":"application/json"})
    assert status == 201
    case = payload["data"]["id"]
    body, headers = multipart(manifest().model_dump(mode="json"), [("f", "events.json", canonical([event()]))])
    status, payload = call(app, "POST", f"/api/v1/investigations/{case}/imports", body, headers)
    assert status == 200, payload
    assert payload["data"]["accepted"] == 1
    service = app.state.service
    ref = service.events(case, 1)[0]["source_evidence"][0]
    query = urlencode({"revision":1,"evidence_ids":ref["evidence_id"]})
    status, evidence = call(app, "GET", f"/api/v1/investigations/{case}/evidence?{query}")
    assert status == 200
    assert evidence["data"]["evidence"] == service.evidence(case, 1, [ref["evidence_id"]])
    restarted = create_app(tmp_path / "rest.sqlite3", token=TOKEN)
    assert call(restarted, "GET", f"/api/v1/investigations/{case}/evidence?{query}")[1]["data"] == evidence["data"]
    status, metadata = call(restarted, "GET", f"/api/v1/investigations/{case}?revision=1")
    assert status == 200 and metadata["data"]["event_count"] == 1


@pytest.mark.parametrize("headers,auth", [({},False), ({"authorization":"Bearer wrong"},True), ({"host":"evil.invalid"},True), ({"host":"127.0.0.1:9000"},True), ({"origin":"https://evil.invalid"},True), ({"origin":"null"},True)])
def test_rest_access_guards(tmp_path, headers, auth):
    app = create_app(tmp_path / "rest.sqlite3", token=TOKEN)
    status, payload = call(app, "POST", "/api/v1/investigations", b"{}", headers, auth)
    assert status == 403 and payload["error"] == "FORBIDDEN"
    with app.state.service.store.connection() as db:
        assert db.execute("SELECT COUNT(*) FROM investigations").fetchone()[0] == 0


@pytest.mark.parametrize("body,headers,code", [(b'{}', {"content-type":"application/xml"},415), (b'{}', {"content-encoding":"gzip"},415), (b'{"name":"a","name":"b"}', {"content-type":"application/json"},400), (b'{}', {"content-length":str(MAX_REQUEST+1)},413)])
def test_rest_unsupported_and_bounded(tmp_path, body, headers, code):
    app = create_app(tmp_path / "rest.sqlite3", token=TOKEN)
    assert call(app, "POST", "/api/v1/investigations", body, headers)[0] == code


def test_rest_error_no_exception_or_secret_echo(tmp_path, monkeypatch):
    app = create_app(tmp_path / "rest.sqlite3", token=TOKEN)
    def fail(*args):
        raise RuntimeError("SYNTHETIC_SECRET_EXCEPTION")
    monkeypatch.setattr(app.state.service.store, "create", fail)
    status, payload = call(app, "POST", "/api/v1/investigations", canonical({"name":"case"}), {"content-type":"application/json"})
    assert status == 500 and payload["error"] == "INTERNAL_ERROR"
    assert "SYNTHETIC_SECRET_EXCEPTION" not in json.dumps(payload)


def test_persisted_t01_findings_resolve_original_jsonl_and_contract_pointers(context):
    from flowtrace.application.analyze import analyze_operation
    service, case = context
    raw = canonical(event()) + b"\n" + canonical(event(request_id="other"))
    imported(context, raw, kind="events_jsonl")
    imported(context, CONTRACT.read_bytes(), kind="openapi_json", base=1)
    events = service.events(case, 2)
    results = [analyze_operation(*service.operation_inputs(case, 2, e["id"])) for e in events]
    assert results[0].analysis_id != results[1].analysis_id
    assert results[0].event.id != results[1].event.id
    for result in results:
        assert result.outcome == "issues_detected"
        assert result.findings
        resolved = service.evidence(case, 2, [r.evidence_id for r in result.evidence])
        assert all(digest(e["excerpt"]) == e["reference"]["excerpt_sha256"] for e in resolved)
        assert any(e["origin"].get("line") in (1,2) for e in resolved)
        assert any("/components/schemas/" in e["reference"]["locator"] for e in resolved)
        assert all(f.verification.status == "not_tested" for f in result.findings)


def test_persisted_redacted_required_field_is_unknown(context):
    from flowtrace.application.analyze import analyze_operation
    service, case = context
    record = event()
    record["http"]["request"]["body"]["value"]["currency"] = "SYNTHETIC_CURRENCY_SECRET"
    imported(context, canonical([record]), redact_pointers=["/http/request/body/value/currency"])
    imported(context, CONTRACT.read_bytes(), kind="openapi_json", base=1)
    e = service.events(case, 2)[0]
    result = analyze_operation(*service.operation_inputs(case, 2, e["id"]))
    assert result.outcome == "insufficient_evidence" and not result.findings
    assert service.evidence(case, 2, [r.evidence_id for r in result.evidence])


def test_cross_case_contract_selection_rejected(context):
    service, case = context
    other = service.store.create(CreateCase(name="other"))["id"]
    result = imported((service, other), CONTRACT.read_bytes(), kind="openapi_json")
    choice = dict(base_revision=0, contract_selections=[dict(service="payments", environment="demo", api_version="1", source_id=result["sources"][0]["id"])])
    assert_error("INVALID_SELECTION", lambda: service.import_files(case, ImportManifest.model_validate_json(canonical(choice)), {}))


def test_incoming_selection_and_explicit_choice_survive_imports(context):
    service, case = context
    data = manifest(kind="openapi_json").model_dump(mode="json")
    data["contract_selections"] = [dict(service="payments", environment="demo", api_version="1", upload_id="f")]
    first = service.import_files(case, ImportManifest.model_validate_json(canonical(data)), {"f":("a.json",CONTRACT.read_bytes())})
    second = imported(context, CONTRACT.read_bytes(), kind="openapi_json", base=1)
    assert second["selections"] == first["selections"]


def test_contract_secret_named_properties_remain_definitions_but_examples_redact(context):
    contract = json.loads(CONTRACT.read_bytes())
    contract["components"]["schemas"]["Credentials"] = dict(type="object", properties={"password":{"type":"string"}}, example={"password":"SYNTHETIC_CONTRACT_SECRET"})
    result = imported(context, canonical(contract), kind="openapi_json")
    assert result["accepted"] == 1
    assert b"SYNTHETIC_CONTRACT_SECRET" not in context[0].store.path.read_bytes()
    assert b'"password":{"type":"string"}' in context[0].store.path.read_bytes()


def test_redaction_must_not_change_contract_constraints(context):
    contract = json.loads(CONTRACT.read_bytes())
    contract["components"]["schemas"]["Credentials"] = dict(type="string", enum=["token=SYNTHETIC_SECRET_ENUM"])
    assert_error("INVALID_CONTRACT", lambda: imported(context, canonical(contract), kind="openapi_json"))


@pytest.mark.parametrize("timestamp,quality", [("2026-11-20T09:01:00-06:00","exact"), ("2026-11-20T09:01:00","invalid"), ("nonsense","invalid"), (None,"missing")])
def test_timestamp_mapping_never_invents_timezone(context, timestamp, quality):
    imported(context, canonical([event(timestamp=timestamp)]))
    mapped = context[0].events(context[1], 1)[0]
    assert mapped["timestamp_quality"] == quality
    assert mapped["timestamp_raw"] == timestamp
    assert mapped["timestamp"] == ("2026-11-20T15:01:00+00:00" if quality == "exact" else None)


def test_large_multipart_never_spools_raw_secret(tmp_path, monkeypatch):
    import tempfile
    def forbidden(*args, **kwargs):
        pytest.fail("Raw multipart rolled to disk")
    monkeypatch.setattr(tempfile, "TemporaryFile", forbidden)
    app = create_app(tmp_path / "rest.sqlite3", token=TOKEN)
    service = app.state.service
    case = service.store.create(CreateCase(name="large"))["id"]
    record = event()
    record["http"]["request"]["body"]["value"]["password"] = "SYNTHETIC_LARGE_SECRET" + "x" * (1024 * 1024)
    body, headers = multipart(manifest().model_dump(mode="json"), [("f","large.json",canonical([record]))])
    status, result = call(app, "POST", f"/api/v1/investigations/{case}/imports", body, headers)
    assert status == 200, result
    assert b"SYNTHETIC_LARGE_SECRET" not in Path(service.store.path).read_bytes()


def test_chunked_limit_without_content_length(tmp_path):
    app = create_app(tmp_path / "rest.sqlite3", token=TOKEN)
    status, payload = call(app,"POST","/api/v1/investigations",headers={"content-length":None},chunks=[b"x" * MAX_REQUEST,b"x"])
    assert status == 413 and payload["error"] == "LIMIT_EXCEEDED"


def test_pagination_is_bound_to_case_and_revision(tmp_path):
    app = create_app(tmp_path / "rest.sqlite3", token=TOKEN)
    service = app.state.service
    case = service.store.create(CreateCase(name="catalog"))["id"]
    contract = json.loads(CONTRACT.read_bytes())
    for i in range(3):
        contract["paths"][f"/other{i}"] = deepcopy(contract["paths"]["/payments"])
        contract["paths"][f"/other{i}"]["post"].pop("operationId", None)
    imported((service,case),canonical(contract),kind="openapi_json")
    path = f"/api/v1/investigations/{case}/operations?revision=1&limit=2"
    status, first = call(app,"GET",path)
    assert status == 200
    cursor = first["data"]["next_cursor"]
    status, second = call(app,"GET",path+"&cursor="+cursor)
    assert status == 200 and second["data"]["next_cursor"] is None
    ids = [op["id"] for p in (first,second) for op in p["data"]["operations"]]
    assert len(set(ids)) == 4
    assert call(app,"GET",path+"&cursor=invalid")[0] == 400
    imported((service,case), base=1)
    assert call(app,"GET",path.replace("revision=1","revision=2")+"&cursor="+cursor)[0] == 400
    other = service.store.create(CreateCase(name="other"))["id"]
    imported((service,other),CONTRACT.read_bytes(),kind="openapi_json")
    assert call(app,"GET",path.replace(case,other)+"&cursor="+cursor)[0] == 400


def test_unsupported_schema_catalog_is_explicit(context):
    contract = json.loads(CONTRACT.read_bytes())
    for schema in contract["components"]["schemas"].values():
        if "properties" in schema:
            schema["properties"]["extra"] = {"type":"string", "pattern":"^a"}
    imported(context,canonical(contract),kind="openapi_json")
    operations = context[0].catalog(context[1],1)
    assert any(o["unsupported_schema_keywords"] for o in operations)


def test_bounded_multipart_and_form_errors(tmp_path):
    app = create_app(tmp_path / "rest.sqlite3", token=TOKEN)
    service = app.state.service
    case = service.store.create(CreateCase(name="invalid"))["id"]
    for files in [[("f","a.json",canonical([event()])),("f","b.json",b"[]")], [("x","a.json",b"[]")], [(f"f{i}","a.json",b"[]") for i in range(21)]]:
        body, headers = multipart(manifest().model_dump(mode="json"), files)
        assert call(app,"POST",f"/api/v1/investigations/{case}/imports",body,headers)[0] == 400
    assert service.get_case(case)["revision"] == 0


def test_allowed_origin_preflight_and_selection_only_rest(tmp_path):
    app = create_app(tmp_path / "rest.sqlite3", token=TOKEN)
    status, _ = call(app,"OPTIONS","/api/v1/investigations",auth=False,headers={"origin":"http://localhost:3000", "access-control-request-method":"POST", "access-control-request-headers":"authorization, content-type"})
    assert status == 204
    service = app.state.service
    case = service.store.create(CreateCase(name="empty"))["id"]
    status, payload = call(app,"POST",f"/api/v1/investigations/{case}/imports",canonical({"base_revision":0}),{"content-type":"application/json"})
    assert status == 200 and payload["data"]["idempotent"]


def test_more_than_fifty_evidence_ids_rejected(context):
    assert_error("INVALID_INPUT",lambda: context[0].evidence(context[1],0,[str(i) for i in range(51)]))


@pytest.mark.parametrize("property_name", ["example", "examples", "default", "description", "x-custom"])
def test_annotation_named_property_cannot_bypass_constraint_redaction(context, property_name):
    contract = json.loads(CONTRACT.read_bytes())
    contract["components"]["schemas"]["Additional"] = {"type":"object", "properties":{property_name:{"enum":["token=SYNTHETIC_SECRET"]}}}
    assert_error("INVALID_CONTRACT",lambda: imported(context,canonical(contract),kind="openapi_json"))


def test_json_integer_limit_is_safe_error(context):
    raw = b'[{"attempt":' + b'1'*5000 + b'}]'
    assert_error("INVALID_INPUT",lambda: imported(context,raw))


@pytest.mark.parametrize("doc", [dict(base_revision=0,files=[dict(upload_id="f",kind="events_json",url="https://example.invalid")]), dict(base_revision=0,mapping_profile="guessed"), dict(base_revision=-1),dict(base_revision=0,files=[dict(upload_id="f",kind="yaml")])])
def test_manifest_rejects_unsafe_or_unsupported_fields(doc):
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        ImportManifest.model_validate_json(canonical(doc))


def test_multiple_files_limit_and_missing_bindings(context):
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        ImportManifest.model_validate_json(canonical(dict(base_revision=0,files=[dict(upload_id=f"f{i}",kind="events_json") for i in range(21)])))
    assert_error("INVALID_CONTRACT",lambda: imported(context,CONTRACT.read_bytes(),kind="openapi_json",service=None))


def test_input_null_and_absence_remain_distinct(context):
    from flowtrace.application.analyze import analyze_operation
    service,case=context
    records=[]
    for body in [dict(state="present",media_type="application/json",value=None),dict(state="not_captured"),dict(state="absent_on_wire")]:
        record=event();record["http"]["request"]["body"]=body;records.append(record)
    imported(context,canonical(records))
    imported(context,CONTRACT.read_bytes(),kind="openapi_json",base=1)
    results=[analyze_operation(*service.operation_inputs(case,2,e["id"])) for e in service.events(case,2)]
    assert [r.outcome for r in results] == ["issues_detected","insufficient_evidence","issues_detected"]


def test_t01_valid_persisted_control(context):
    from flowtrace.application.analyze import analyze_operation
    service,case=context
    valid=json.loads(Path("tests/fixtures/requests/valid.json").read_bytes())
    imported(context,canonical([valid]))
    imported(context,CONTRACT.read_bytes(),kind="openapi_json",base=1)
    result=analyze_operation(*service.operation_inputs(case,2,service.events(case,2)[0]["id"]))
    assert result.outcome == "no_issues_in_supported_checks"


def test_secret_bearing_redaction_pointer_is_rejected_before_persistence(context):
    service, case = context
    secret = "SYNTHETIC_METADATA_SECRET"
    with pytest.raises(IntakeError):
        imported(context, redact_pointers=("/token=" + secret,))
    assert service.get_case(case)["revision"] == 0
    assert secret.encode() not in Path(service.store.path).read_bytes()
