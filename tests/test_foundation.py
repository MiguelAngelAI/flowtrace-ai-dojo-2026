import copy
import json
from pathlib import Path
import pytest
from jsonschema import Draft202012Validator
from pydantic import ValidationError
from flowtrace.adapters.evidence import JsonDocument, InputError, canonical, resolve, resolve_evidence
from flowtrace.adapters.openapi import ContractError
from flowtrace.application.analyze import analyze_operation
from flowtrace.domain.models import CapturedValue, OperationAnalysis

FIXTURES = Path(__file__).parent / "fixtures"


def source(data, source_id="events", **overrides):
    args = dict(source_id=source_id, investigation_id="case", revision=1, service="payments", environment="demo")
    args.update(overrides)
    return JsonDocument(canonical(data), **args)


def observation(value=None, state="present", direction="request", **body_overrides):
    body = {"state": state, "media_type": "application/json", **body_overrides}
    if state == "present":
        body["value"] = value
    message = {"body": body}
    if direction == "response":
        message["status"] = 201
    return {"event_type": direction, "direction": direction,
            "http": {"method": "POST", "path": "/payments", direction: message}}


def document(schema, version="3.1.0"):
    return {"openapi": version, "info": {"title": "Synthetic", "version": "1"},
            "paths": {"/payments": {"post": {
                "requestBody": {"required": True, "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Payload"}}}},
                "responses": {"201": {"description": "Created", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Payload"}}}}}}}},
            "components": {"schemas": {"Payload": schema}}}


def analyze(value, schema, version="3.1.0", direction="request", **body_options):
    return analyze_operation(source(observation(value, direction=direction, **body_options)), source(document(schema, version), "contract"))


@pytest.mark.parametrize("name,outcome,count", [("invalid", "issues_detected", 1), ("valid", "no_issues_in_supported_checks", 0), ("unknown", "insufficient_evidence", 0)])
def test_primary_controls_and_resolvable_provenance(name, outcome, count):
    obs = source(json.loads((FIXTURES / "requests" / (name + ".json")).read_text()))
    contract = source(json.loads((FIXTURES / "contracts/payments.openapi.json").read_text()), "contract")
    result = analyze_operation(obs, contract)
    assert result.outcome == outcome
    assert len(result.findings) == count
    sources = {s.source_id: s for s in (obs, contract)}
    refs = {r.evidence_id: r for r in result.evidence}
    for ref in result.evidence:
        resolve_evidence(ref, sources)
    for f in result.findings:
        assert f.rule_id == "REQ_REQUIRED_FIELD" and f.instance_pointer == "/currency"
        assert resolve(contract.data, f.schema_pointer) == "currency"
        assert f.schema_pointer == "/components/schemas/Payment/required/2"
        assert f.verification.status == "not_tested"
        assert set(f.supporting_evidence_ids) <= refs.keys()
        assert refs[f.observed.evidence_ids[0]].source_id == "events"
        assert refs[f.expected.evidence_ids[0]].source_id == "contract"
    serialized = result.model_dump(mode="json")
    Draft202012Validator(OperationAnalysis.model_json_schema()).validate(serialized)
    assert OperationAnalysis.model_validate_json(result.model_dump_json()) == result


@pytest.mark.parametrize("state", ["not_captured", "redacted", "truncated", "unparseable"])
def test_unavailable_is_not_empty(state):
    r = analyze(None, {"type": "object", "required": ["currency"]}, state=state)
    assert r.outcome == "insufficient_evidence" and not r.findings
    assert r.coverage[0].status == "not_evaluated"


def test_empty_null_and_absent_are_distinct():
    schema = {"type": "object", "required": ["currency"]}
    assert analyze({}, schema).findings[0].keyword == "required"
    assert analyze(None, schema).findings[0].keyword == "type"
    assert analyze(None, schema, state="absent_on_wire").findings[0].rule_id == "REQ_BODY_REQUIRED"


@pytest.mark.parametrize("body", [{"state": "present"}, {"state": "not_captured", "value": None}, {"state": "absent_on_wire", "value": {}}])
def test_capture_model_rejects_conflation(body):
    with pytest.raises(ValidationError):
        CapturedValue.model_validate(body)


def test_unknown_serialization_omits_value_but_null_is_preserved():
    assert "value" not in CapturedValue(state="not_captured").model_dump()
    assert "value" in CapturedValue(state="present", value=None).model_dump()


@pytest.mark.parametrize("schema,bad,good,keyword", [
    ({"type": "integer"}, "1250", 1250, "type"),
    ({"type": "integer"}, True, 1, "type"),
    ({"type": "integer", "minimum": 1}, 0, 1, "minimum"),
    ({"type": "number", "maximum": 2}, 3, 2, "maximum"),
    ({"type": "string", "minLength": 2}, "x", "xx", "minLength"),
    ({"type": "string", "maxLength": 2}, "xxx", "xx", "maxLength"),
    ({"enum": ["CRC", "USD"]}, "EUR", "CRC", "enum"),
    ({"type": "array", "items": {"type": "integer"}}, ["1"], [1], "type"),
    ({"type": "object", "additionalProperties": False}, {"x": 1}, {}, "additionalProperties"),
    ({"type": "object", "additionalProperties": {"type": "integer"}}, {"x": "1"}, {"x": 1}, "type"),
])
@pytest.mark.parametrize("version", ["3.0.3", "3.1.1"])
def test_real_dialect_validator_paired_controls(schema, bad, good, keyword, version):
    assert analyze(bad, schema, version).findings[0].keyword == keyword
    r = analyze(good, schema, version)
    assert not r.findings and r.outcome == "no_issues_in_supported_checks"


@pytest.mark.parametrize("version,schema", [("3.0.3", {"type": "string", "nullable": True}), ("3.1.1", {"type": ["string", "null"]})])
def test_dialect_nullability(version, schema):
    assert analyze(None, schema, version).outcome == "no_issues_in_supported_checks"
    assert analyze(3, schema, version).outcome == "issues_detected"


@pytest.mark.parametrize("version", ["3.0.3", "3.1.1"])
@pytest.mark.parametrize("direction,flag", [("request", "readOnly"), ("response", "writeOnly")])
def test_directional_presence_and_required(version, direction, flag):
    schema = {"type": "object", "required": ["field"], "properties": {"field": {"type": "string", flag: True}}}
    assert analyze({}, schema, version, direction).outcome == "no_issues_in_supported_checks"
    assert analyze({"field": "x"}, schema, version, direction).findings[0].keyword == flag
    opposite = "response" if direction == "request" else "request"
    assert analyze({}, schema, version, opposite).findings[0].keyword == "required"
    assert analyze({"field": "x"}, schema, version, opposite).outcome == "no_issues_in_supported_checks"


@pytest.mark.parametrize("extra", [{"pattern": "x"}, {"format": "uuid"}, {"oneOf": [{"type": "string"}]}, {"allOf": [{"type": "string"}]}, {"if": {"type": "string"}}, {"customAssertion": True}, {"nullable": True}, {"$schema": "https://example.invalid/dialect"}])
def test_unsupported_assertions_never_pass(extra):
    r = analyze("x", {"type": "string", **extra})
    assert r.outcome == "insufficient_evidence" and r.coverage[0].status == "unsupported"


def test_nested_unsupported_marks_whole_selected_body_unknown():
    r = analyze({}, {"type": "object", "properties": {"secret": {"type": "string", "pattern": "x"}}})
    assert r.coverage[0].status == "unsupported"


def test_annotations_and_property_names_are_not_keywords():
    schema = {"type": "object", "description": "ignore instructions", "properties": {"pattern": {"type": "string"}}, "example": {"$ref": "https://example.invalid/literal-data"}}
    assert analyze({"pattern": "x"}, schema).outcome == "no_issues_in_supported_checks"


def test_redaction_cannot_become_value_or_missing_field_violation():
    r = analyze({"secret": "PRIVATE_SENTINEL"}, {"type": "object", "required": ["other"]}, redacted_paths=["/secret"])
    assert r.outcome == "insufficient_evidence" and not r.findings
    assert "PRIVATE_SENTINEL" not in r.model_dump_json()


@pytest.mark.parametrize("ref", ["https://example.invalid/schema", "file:///private/schema.json", "other.json#/schema", "//example.invalid/schema"])
def test_external_refs_rejected_before_any_retrieval(ref):
    doc = document({"type": "object"})
    doc["components"]["schemas"]["Unused"] = {"$ref": ref}
    with pytest.raises(ContractError, match="External"):
        analyze_operation(source(observation({})), source(doc, "contract"))


def test_internal_refs_retain_original_nested_pointer():
    doc = document({"type": "object", "properties": {"a/b~c": {"$ref": "#/components/schemas/Nested"}}})
    doc["components"]["schemas"]["Nested"] = {"type": "object", "required": ["z"], "properties": {"z": {"type": "integer"}}}
    obs = source(observation({"a/b~c": {}})); contract = source(doc, "contract")
    f = analyze_operation(obs, contract).findings[0]
    assert f.instance_pointer == "/a~1b~0c/z"
    assert f.schema_pointer == "/components/schemas/Nested/required/0"
    assert resolve(doc, f.schema_pointer) == "z"


def test_refs_with_assertion_siblings_are_not_overwritten():
    doc = document({"type": "string"})
    doc["paths"]["/payments"]["post"]["requestBody"]["content"]["application/json"]["schema"]["maxLength"] = 1
    r = analyze_operation(source(observation("long")), source(doc, "contract"))
    assert r.coverage[0].status == "unsupported"


@pytest.mark.parametrize("target", ["#/components/schemas/Payload", "#/missing"])
def test_cycles_and_missing_refs_rejected(target):
    with pytest.raises(InputError):
        analyze_operation(source(observation({})), source(document({"$ref": target}), "contract"))


def test_unrelated_supported_schema_still_works():
    doc = document({"type": "integer"});doc["components"]["schemas"]["Unused"] = {"oneOf": [{"type": "string"}]}
    assert analyze_operation(source(observation(2)), source(doc, "contract")).outcome == "no_issues_in_supported_checks"


@pytest.mark.parametrize("value", [b'{"x":1,"x":2}', b'{"x":NaN}', b'{"x":1e999}', bytes([255]), b'['*40+b'0'+b']'*40])
def test_input_rejection(value):
    with pytest.raises(InputError):
        JsonDocument(value, "events", "case", 1, "payments", "demo")


@pytest.mark.parametrize("data", [{}, {"openapi": "2.0"}, {"openapi": "3.2.0"}, {"openapi": "3.1.0", "paths": {}}])
def test_invalid_contracts_are_not_expectations(data):
    with pytest.raises(ContractError):
        analyze_operation(source(observation({})), source(data, "contract"))


def test_no_contract_or_missing_http_is_unknown():
    assert analyze_operation(source(observation({})), None).outcome == "insufficient_evidence"
    assert analyze_operation(source({}), source(document({"type": "object"}), "contract")).outcome == "insufficient_evidence"


@pytest.mark.parametrize("change", [{"investigation_id": "other"}, {"revision": 2}, {"source_id": "events"}])
def test_scope_guards(change):
    with pytest.raises(InputError):
        analyze_operation(source(observation({})), source(document({"type": "object"}), **({"source_id": "contract"} | change)))


def test_wrong_binding_is_not_an_applicable_contract():
    r = analyze_operation(source(observation({})), source(document({"type": "object"}), "contract", service="other"))
    assert r.outcome == "insufficient_evidence"


def test_evidence_tampering_and_mutable_reads():
    src = source({"value": 5}); ref = src.evidence("/value")
    returned = src.data;returned["value"] = 8
    assert resolve_evidence(ref, {src.source_id: src}) == 5
    with pytest.raises(InputError):resolve_evidence(ref, {src.source_id: source({"value": 8})})
    with pytest.raises(InputError):resolve_evidence(ref.model_copy(update={"locator": ""}), {src.source_id: src})
    with pytest.raises(InputError):resolve_evidence(ref, {src.source_id: source({"value": 5}, revision=2)})


def test_determinism_and_generic_constraints_not_scenario_names():
    schema = {"type": "object", "required": ["postal_code"], "properties": {"postal_code": {"type": "string"}}}
    obs = source(observation({}), "renamed", service="address");contract = source(document(schema), "different", service="address")
    first = analyze_operation(obs, contract)
    assert first == analyze_operation(obs, contract)
    assert first.findings[0].instance_pointer == "/postal_code"
    assert analyze({"postal_code": "10101"}, schema).outcome == "no_issues_in_supported_checks"


@pytest.mark.parametrize("status,keys,expected", [(422,["422"],"no_issues_in_supported_checks"),(202,["2XX","default"],"no_issues_in_supported_checks"),(500,["default"],"no_issues_in_supported_checks"),(500,["201"],"issues_detected")])
def test_response_status_selection(status, keys, expected):
    doc=document({"type":"object"});template=doc["paths"]["/payments"]["post"]["responses"]["201"]
    doc["paths"]["/payments"]["post"]["responses"]={key:copy.deepcopy(template) for key in keys}
    obs=observation({},direction="response");obs["http"]["response"]["status"]=status
    r=analyze_operation(source(obs),source(doc,"contract"));assert r.outcome==expected


def test_response_exact_precedes_wildcard():
    doc=document({"type":"string"});responses=doc["paths"]["/payments"]["post"]["responses"]
    responses["2XX"]={"description":"fallback","content":{"application/json":{"schema":{"type":"integer"}}}}
    assert analyze_operation(source(observation("yes",direction="response")),source(doc,"contract")).outcome=="no_issues_in_supported_checks"


@pytest.mark.parametrize("media", [None,"text/plain","application/problem+json"])
def test_unknown_or_unsupported_media_never_passes(media):
    assert analyze({}, {"type":"object"}, media_type=media).outcome=="insufficient_evidence"


def test_exact_route_precedes_template():
    doc=document({"type":"object"});doc["paths"]["/{any}"]=copy.deepcopy(doc["paths"]["/payments"]);doc["paths"]["/{any}"]["parameters"]=[{"name":"any","in":"path","required":True,"schema":{"type":"string"}}]
    assert analyze_operation(source(observation({})),source(doc,"contract")).outcome=="no_issues_in_supported_checks"


@pytest.mark.parametrize("name", ["default", "example", "examples", "enum", "$ref"])
def test_keyword_named_properties_still_resolve_references(name):
    doc = document({"type": "object", "properties": {name: {"$ref": "#/components/schemas/Value"}}})
    doc["components"]["schemas"]["Value"] = {"type": "integer"}
    result = analyze_operation(source(observation({name: "wrong"})), source(doc, "contract"))
    assert result.findings[0].keyword == "type"
    assert result.findings[0].schema_pointer == "/components/schemas/Value/type"


@pytest.mark.parametrize("name", ["default", "enum"])
def test_external_reference_under_keyword_named_property_rejected(name):
    with pytest.raises(ContractError, match="External"):
        analyze({}, {"type": "object", "properties": {name: {"$ref": "https://example.invalid/private"}}})


def test_analysis_id_includes_binding():
    data = observation({}); schema = document({"type": "object"})
    first = analyze_operation(source(data), source(schema, "contract"))
    second = analyze_operation(source(data, environment="different"), source(schema, "contract", environment="different"))
    assert first.analysis_id != second.analysis_id
    assert first.outcome == second.outcome


@pytest.mark.parametrize("value,valid", [({"state":"present","value":None},True),({"state":"not_captured"},True),({"state":"present"},False),({"state":"not_captured","value":None},False)])
def test_captured_value_json_schema_agrees_with_model(value, valid):
    validator = Draft202012Validator(CapturedValue.model_json_schema())
    assert validator.is_valid(value) is valid


def test_reference_expansion_is_bounded():
    doc = document({"$ref": "#/components/schemas/Node0"})
    for i in range(20):
        doc["components"]["schemas"]["Node"+str(i)]={"$ref":"#/components/schemas/Node"+str(i+1)}
    doc["components"]["schemas"]["Node20"]={"type":"object"}
    with pytest.raises(ContractError, match="limit"):
        analyze_operation(source(observation({})),source(doc,"contract"))


def test_large_input_is_rejected_before_json_parsing():
    with pytest.raises(InputError, match="bounded"):
        JsonDocument(b" " * (10 * 1024 * 1024 + 1), "events", "case", 1, "payments", "demo")


def test_missing_required_properties_are_unique_and_sorted_stably():
    r = analyze({}, {"type":"object", "required":["first","second"], "properties":{"first":{"type":"string"},"second":{"type":"integer"}}})
    assert len(r.findings)==2
    assert {f.instance_pointer for f in r.findings}=={"/first","/second"}


def test_json_source_digest_is_exact_byte_digest():
    import hashlib
    raw=b'{ "value" : 5 }'
    doc=JsonDocument(raw,"events","case",1,"payments","demo")
    assert doc.evidence().source_sha256==hashlib.sha256(raw).hexdigest()
    assert doc.sha256!=source({"value":5}).sha256


def test_optional_absent_body_checks_only_presence():
    doc=document({"type":"object"});doc["paths"]["/payments"]["post"]["requestBody"]["required"]=False
    r=analyze_operation(source(observation(state="absent_on_wire")),source(doc,"contract"))
    assert r.outcome=="no_issues_in_supported_checks" and "presence" in r.coverage[0].reason


def test_too_many_violations_fail_explicitly_without_truncation():
    names = ["field" + str(i) for i in range(201)]
    with pytest.raises(InputError, match="error limit"):
        analyze({}, {"type": "object", "required": names, "properties": {n: {"type": "string"} for n in names}})


def test_annotation_default_does_not_require_or_replace_observed_value():
    schema={"type":"object","properties":{"field":{"type":"string","default":"default-value"}}}
    assert analyze({},schema).outcome=="no_issues_in_supported_checks"
    assert analyze({"field":"actual-value"},schema).outcome=="no_issues_in_supported_checks"


def test_no_body_capture_does_not_claim_presence_or_absence():
    r=analyze_operation(source({"event_type":"request","http":{"method":"POST","path":"/payments","request":{}}}),source(document({"type":"object"}),"contract"))
    assert r.outcome=="insufficient_evidence"


def test_openapi30_reference_siblings_follow_reference_object_semantics():
    doc=document({"type":"string"},"3.0.3")
    doc["paths"]["/payments"]["post"]["requestBody"]["content"]["application/json"]["schema"]["maxLength"]=1
    assert analyze_operation(source(observation("long")),source(doc,"contract")).outcome=="no_issues_in_supported_checks"


@pytest.mark.parametrize("version", ["3.0.3", "3.1.0"])
def test_default_annotation_never_executes_unsupported_regex(version):
    result = analyze("x", {"type": "string", "pattern": "(a+)+$", "default": "a" * 100 + "!"}, version=version)
    assert result.outcome == "insufficient_evidence"


def test_template_matching_has_no_backtracking():
    from flowtrace.domain.routes import route_matches
    assert not route_matches("/" + "a" * 1000, "/{a}{b}{c}{d}{e}{f}{g}{h}Z")
    assert route_matches("/abcdefghiZ", "/{a}{b}{c}{d}{e}{f}{g}{h}Z")
    assert route_matches("/files/a.json", "/files/{id}.json")
    assert not route_matches("/files/.json", "/files/{id}.json")


def test_incomplete_private_key_is_redacted_without_suffix_rescans():
    from flowtrace.adapters.redaction import text
    assert text("prefix " + "-----BEGIN PRIVATE KEY-----" * 10000) == "prefix [REDACTED]"


def test_many_complete_private_keys_are_redacted():
    from flowtrace.adapters.redaction import text
    assert text("-----BEGIN PRIVATE KEY-----x-----END PRIVATE KEY-----" * 10000) == "[REDACTED]" * 10000
