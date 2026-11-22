"""Pure single-operation analysis over explicitly supplied immutable JSON bytes."""
from flowtrace.domain.routes import route_matches
from flowtrace.adapters.evidence import InputError, JsonDocument, identifier, pointer
from flowtrace.adapters.openapi import prepare_contract, payload_errors, unsupported_keywords, UnsupportedDialect, ContractPreparation
from flowtrace.domain.models import (
    EventInput, CanonicalEvent, HTTPObservation, ServiceBinding, Finding,
    Assertion, Coverage, OperationAnalysis,
)
import re


def analyze_operation(observation: JsonDocument, contract: JsonDocument | None, *, contracts: ContractPreparation | None = None) -> OperationAnalysis:
    """No I/O, clock, model, fixture IDs, persistence or request execution."""
    try:
        observed = EventInput.model_validate_json(observation.raw)
    except ValueError as exc:
        raise InputError("Invalid observation envelope") from exc
    if observed.event_type in {"request", "response"} and observed.direction != observed.event_type:
        raise InputError("Observation direction conflicts with event type")
    root_ref = observation.evidence()
    # The result contains an event summary and source references, never raw payloads.
    http = observed.http
    event = CanonicalEvent(
        event_type=observed.event_type, direction=observed.direction,
        http=HTTPObservation(method=http.method, path=http.path) if http else None,
        id=identifier(observation.investigation_id, observation.source_id, observation.sha256, observation.service, observation.environment, root_ref.evidence_id),
        investigation_id=observation.investigation_id, revision=observation.revision,
        service=ServiceBinding(name=observation.service, environment=observation.environment),
        source_evidence=(root_ref,),
    )
    evidence = {root_ref.evidence_id: root_ref}; findings = {}

    def add(ref):
        evidence[ref.evidence_id] = ref
        return ref

    def result(status, reason):
        ordered = tuple(findings[k] for k in sorted(findings))
        outcome = ("issues_detected" if ordered else
                   "no_issues_in_supported_checks" if status == "pass" else "insufficient_evidence")
        refs = tuple(evidence[k] for k in sorted(evidence))
        return OperationAnalysis(
            analysis_id=identifier("0.1.0", observation.investigation_id, observation.revision,
                                   observation.source_id, observation.sha256, root_ref.evidence_id,
                                   contract.source_id if contract else None,
                                   contract.sha256 if contract else None,
                                   observation.service, observation.environment,
                                   contract.service if contract else None, contract.environment if contract else None),
            investigation_id=observation.investigation_id, revision=observation.revision,
            event=event, outcome=outcome,
            completeness="partial" if status in {"unsupported", "not_evaluated"} else "complete_for_declared_scope",
            findings=ordered, evidence=refs,
            coverage=(Coverage(status=status, reason=reason, evidence_ids=tuple(r.evidence_id for r in refs)),),
        )

    if contract is None:
        return result("not_evaluated", "No applicable selected contract")
    if (contract.investigation_id, contract.revision) != (observation.investigation_id, observation.revision):
        raise InputError("Cross-case or cross-revision contract")
    if contract.source_id == observation.source_id:
        raise InputError("Observation and contract require distinct source identities")
    if (contract.service, contract.environment) != (observation.service, observation.environment):
        return result("not_evaluated", "Selected contract binding does not match observation")
    try:
        prepared = contracts.get(contract) if contracts is not None else prepare_contract(contract)
    except UnsupportedDialect:
        add(contract.evidence())
        return result("unsupported", "Selected contract declares an unsupported custom dialect")
    doc = prepared.document
    add(contract.evidence())
    if doc.get("jsonSchemaDialect", "https://spec.openapis.org/oas/3.1/dialect/base") != "https://spec.openapis.org/oas/3.1/dialect/base":
        return result("unsupported", "Custom JSON Schema dialect is unsupported")
    if not http or not http.method or not http.path:
        return result("not_evaluated", "Method or path was not captured")
    method = http.method.lower()
    if method not in {"get", "put", "post", "delete", "options", "head", "patch", "trace"}:
        return result("not_evaluated", "Unsupported HTTP method")
    if not http.path.startswith("/") or "?" in http.path or "#" in http.path:
        return result("not_evaluated", "Expected service-relative path without query or fragment")
    paths = doc.get("paths", {})
    if http.path in paths:
        matches = [http.path]  # exact route wins, even if that method is absent
    else:
        matches = []
        for template in paths:
            if template.startswith("x-"):
                continue
            if route_matches(http.path, template):
                matches.append(template)
    if len(matches) != 1:
        return result("not_evaluated", "No unique applicable operation")
    route = matches[0]; op_path = ("paths", route, method)
    operation = paths[route].get(method)
    if not isinstance(operation, dict):
        return result("not_evaluated", "No contract operation for method")
    add(contract.evidence(prepared.origin(op_path)))
    direction = observed.direction
    message = http.request if direction == "request" else http.response

    def violation(keyword, instance_location, schema_location, constraint, obs_ref, rule=None):
        exp_ref = add(contract.evidence(schema_location)); add(obs_ref)
        fid = identifier("rule-v1", event.id, keyword, instance_location, exp_ref.evidence_id)
        findings[fid] = Finding(
            id=fid, rule_id=rule or "BODY_" + keyword.upper(), keyword=keyword,
            category="unexpected_response" if keyword == "status" else "contract_violation",
            instance_pointer=instance_location, schema_pointer=schema_location,
            observed=Assertion(description="Captured evidence violates the selected constraint", evidence_ids=(obs_ref.evidence_id,), pointer=instance_location),
            expected=Assertion(description="Selected OpenAPI contract constraint", evidence_ids=(exp_ref.evidence_id,), pointer=schema_location, constraint=constraint),
            affected_event_id=event.id, supporting_evidence_ids=(obs_ref.evidence_id, exp_ref.evidence_id),
        )

    if direction == "request":
        if "requestBody" not in operation:
            return result("not_evaluated", "Operation has no request body schema")
        container_path = op_path + ("requestBody",)
        container = operation["requestBody"]
    else:
        if message is None or message.status is None:
            return result("not_evaluated", "Response status was not captured")
        responses = operation["responses"]
        selected = next((x for x in (str(message.status), str(message.status // 100) + "XX", "default") if x in responses), None)
        if selected is None:
            obs_ref = observation.evidence("/http/response/status")
            violation("status", "/http/response/status", prepared.origin(op_path + ("responses",)), sorted(responses), obs_ref, "UNEXPECTED_RESPONSE")
            return result("fail", "Response status is not covered by the selected operation")
        container_path = op_path + ("responses", selected)
        container = responses[selected]
    body_path = "/http/" + direction + "/body"
    body = message.body if message else None
    if body is None:
        return result("not_evaluated", "Body capture is missing")
    if body.state not in {"present", "absent_on_wire"} or body.redacted_paths:
        availability = "redacted" if body.state == "redacted" or body.redacted_paths else "unavailable"
        add(observation.evidence(body_path, availability))
        return result("not_evaluated", "Body is unavailable or partially redacted; no value constraints were evaluated")
    if body.state == "absent_on_wire":
        obs_ref = add(observation.evidence(body_path))
        if direction == "request":
            if container.get("required", False):
                violation("required", "", prepared.origin(container_path + ("required",)), True, obs_ref, "REQ_BODY_REQUIRED")
                return result("fail", "Required request body was explicitly absent on wire")
            return result("pass", "Only optional request-body presence was checked; no payload exists")
        return result("not_evaluated", "Response body absent; no payload schema validation")
    if not body.media_type:
        return result("not_evaluated", "Captured media type is unavailable")
    media_type = body.media_type.partition(";")[0].strip().lower()
    if media_type != "application/json" and not media_type.endswith("+json"):
        return result("unsupported", "Only explicitly declared JSON bodies are supported")
    media = container.get("content", {}).get(media_type)
    if not media or "schema" not in media:
        return result("not_evaluated", "No schema for captured media type; no media type was guessed")
    schema_path = container_path + ("content", media_type, "schema")
    schema = media["schema"]
    add(contract.evidence(prepared.origin(schema_path)))
    body_ref = add(observation.evidence(body_path + "/value"))
    unsupported = unsupported_keywords(schema, prepared.dialect)
    if unsupported:
        # Whole selected body is conservatively unknown; other operations remain usable.
        return result("unsupported", "Selected body schema contains unsupported assertion/dialect keywords or boolean schemas")
    errors = payload_errors(schema, body.value, prepared.dialect, direction)
    handled_required = set()
    for error in errors:
        instance_path = tuple(error.absolute_path)
        error_path = tuple(error.absolute_schema_path)
        if error.validator == "required":
            key = (instance_path, error_path)
            if key in handled_required:
                continue
            handled_required.add(key)
            for index, name in enumerate(error.validator_value):
                prop = error.schema.get("properties", {}).get(name, {})
                excluded = prop.get("readOnly" if direction == "request" else "writeOnly", False)
                if name not in error.instance and not excluded:
                    violation("required", pointer(instance_path + (name,)), prepared.origin(schema_path + error_path + (index,)), name, body_ref,
                              "REQ_REQUIRED_FIELD" if direction == "request" else "RESP_REQUIRED_FIELD")
        else:
            violation(error.validator, pointer(instance_path), prepared.origin(schema_path + error_path), error.validator_value, body_ref)
    return result("fail" if findings else "pass", "Dialect-aware validation of the complete captured JSON body")
