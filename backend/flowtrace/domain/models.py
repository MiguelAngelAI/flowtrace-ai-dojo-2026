"""Minimal T01 DTOs; transaction-wide AnalysisResult is a later task."""
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, JsonValue, model_validator, model_serializer


class Model(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)


class EvidenceRef(Model):
    evidence_id: str
    investigation_id: str
    revision: int = Field(ge=1)
    source_id: str
    source_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    locator: str  # RFC 6901 document pointer, including empty string for the root
    excerpt_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    availability: Literal["complete", "partial", "redacted", "unavailable"] = "complete"


class CapturedValue(Model):
    model_config = ConfigDict(json_schema_extra={
        "if": {"properties": {"state": {"const": "present"}}, "required": ["state"]},
        "then": {"required": ["value"]},
        "else": {"not": {"required": ["value"]}},
    })
    state: Literal["present", "not_captured", "absent_on_wire", "redacted", "truncated", "unparseable"]
    media_type: str | None = None
    value: JsonValue = None
    redacted_paths: tuple[str, ...] = ()

    @model_validator(mode="after")
    def distinguish_missing_from_null(self):
        has_value = "value" in self.model_fields_set
        if (self.state == "present") != has_value:
            raise ValueError("Only a present capture must carry value, including explicit null")
        return self

    @model_serializer(mode="wrap")
    def omit_uncaptured_value(self, handler):
        data = handler(self)
        if "value" not in self.model_fields_set:
            data.pop("value", None)
        return data


class Message(Model):
    body: CapturedValue | None = None
    headers: CapturedValue | None = None
    query: CapturedValue | None = None
    status: int | None = Field(default=None, ge=100, le=599)


class HTTPObservation(Model):
    method: str | None = None
    path: str | None = None
    request: Message | None = None
    response: Message | None = None


class EventInput(Model):
    event_type: Literal["request", "response", "example", "unknown"] = "unknown"
    direction: Literal["request", "response"] = "request"
    http: HTTPObservation | None = None


class ServiceBinding(Model):
    name: str = Field(min_length=1)
    environment: str = Field(min_length=1)


class CanonicalEvent(EventInput):
    id: str
    investigation_id: str
    revision: int
    schema_version: Literal["1.0"] = "1.0"
    service: ServiceBinding
    source_evidence: tuple[EvidenceRef, ...] = Field(min_length=1)


class Assertion(Model):
    description: str
    evidence_ids: tuple[str, ...] = Field(min_length=1)
    pointer: str
    constraint: JsonValue = None


class Verification(Model):
    status: Literal["not_tested"] = "not_tested"
    scope: Literal["schema_only"] = "schema_only"


class Finding(Model):
    id: str
    rule_id: str
    rule_version: Literal["1"] = "1"
    category: Literal["contract_violation", "unexpected_response"]
    severity: Literal["error"] = "error"
    keyword: str
    instance_pointer: str
    schema_pointer: str
    observed: Assertion
    expected: Assertion
    affected_event_id: str
    supporting_evidence_ids: tuple[str, ...] = Field(min_length=2)
    epistemic_status: Literal["verified_fact"] = "verified_fact"
    uncertainty: tuple[str, ...] = ("Supplied evidence is not proof of authenticity or deployment identity.",)
    next_steps: tuple[str, ...] = ("Inspect the cited observation and contract; execute a separate controlled test for any proposed correction.",)
    verification: Verification = Field(default_factory=Verification)


class Coverage(Model):
    status: Literal["pass", "fail", "not_evaluated", "unsupported"]
    reason: str
    scope: str = "selected_operation_json_body"
    evidence_ids: tuple[str, ...]


class OperationAnalysis(Model):
    schema_version: Literal["1.0"] = "1.0"
    engine_version: Literal["0.1.0"] = "0.1.0"
    analysis_id: str
    investigation_id: str
    revision: int
    event: CanonicalEvent
    outcome: Literal["issues_detected", "no_issues_in_supported_checks", "insufficient_evidence"]
    completeness: Literal["complete_for_declared_scope", "partial"]
    findings: tuple[Finding, ...]
    coverage: tuple[Coverage, ...]
    evidence: tuple[EvidenceRef, ...]
    limitations: tuple[str, ...] = (
        "T01 validates one selected operation body, not a transaction or an executed fix.",
        "Parameters, security schemes, workflow and correlation are not evaluated.",
        "Direct in-memory callers must sanitize inputs; persisted intake supplies sanitized projections.",
    )
