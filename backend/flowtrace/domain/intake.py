"""T02 intake DTOs. No correlation or trusted execution claims."""
from typing import Literal
from pydantic import Field, model_validator
from flowtrace.domain.models import Model, HTTPObservation, EvidenceRef


class IntakeError(ValueError):
    def __init__(self, code="INVALID_INPUT", status=400):
        self.code, self.status = code, status
        super().__init__(code)


class CreateCase(Model):
    name: str = Field(min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=2000)


class FileEntry(Model):
    upload_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
    kind: Literal["events_json", "events_jsonl", "openapi_json", "http_example_json", "workflow_json"]
    service: str | None = Field(default=None, min_length=1, max_length=100)
    environment: str | None = Field(default=None, min_length=1, max_length=100)
    api_version: str | None = Field(default=None, min_length=1, max_length=100)
    redact_pointers: tuple[str, ...] = Field(default=(), max_length=100)


class ContractSelection(Model):
    service: str = Field(min_length=1, max_length=100)
    environment: str = Field(min_length=1, max_length=100)
    api_version: str = Field(min_length=1, max_length=100)
    source_id: str | None = None
    upload_id: str | None = None

    @model_validator(mode="after")
    def one_reference(self):
        if (self.source_id is None) == (self.upload_id is None):
            raise ValueError("Exactly one contract reference required")
        return self


class ImportManifest(Model):
    schema_version: Literal["1.0"] = "1.0"
    mapping_profile: Literal["flowtrace-v1"] = "flowtrace-v1"
    base_revision: int = Field(ge=0)
    files: tuple[FileEntry, ...] = Field(default=(), max_length=20)
    contract_selections: tuple[ContractSelection, ...] = Field(default=(), max_length=100)

    @model_validator(mode="after")
    def unique_ids(self):
        if len({x.upload_id for x in self.files}) != len(self.files):
            raise ValueError("Duplicate upload ID")
        keys = [(x.service, x.environment, x.api_version) for x in self.contract_selections]
        if len(set(keys)) != len(keys):
            raise ValueError("Duplicate selection key")
        return self


class MappedRecord(Model):
    event_type: Literal["request", "response", "log", "span", "example", "unknown"] = "unknown"
    direction: Literal["request", "response"] = "request"
    timestamp: str | None = Field(default=None, max_length=100)
    trace_id: str | None = Field(default=None, max_length=256)
    span_id: str | None = Field(default=None, max_length=256)
    parent_span_id: str | None = Field(default=None, max_length=256)
    request_id: str | None = Field(default=None, max_length=256)
    parent_request_id: str | None = Field(default=None, max_length=256)
    attempt: int | None = Field(default=None, ge=0)
    http: HTTPObservation | None = None


class StoredEvent(MappedRecord):
    id: str
    investigation_id: str
    revision: int
    schema_version: Literal["1.0"] = "1.0"
    source_evidence: tuple[EvidenceRef, ...]
    timestamp_raw: str | None = None
    timestamp_quality: Literal["exact", "invalid", "missing"]
    service: str | None
    environment: str | None
    binding_kind: Literal["declared"] = "declared"
    quality_flags: tuple[str, ...] = ()


class WorkflowStep(Model):
    id: str = Field(min_length=1, max_length=100)
    service: str = Field(min_length=1, max_length=100)
    method: Literal["GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS", "TRACE"]
    path: str = Field(pattern=r"^/[^?#]*$", max_length=500)


class WorkflowDependency(Model):
    source: str = Field(alias="from")
    to: str
    when: Literal["always", "source_response_2xx"]


class Workflow(Model):
    schema_version: Literal["1.0"]
    workflow_id: str = Field(min_length=1, max_length=100)
    environment: str = Field(min_length=1, max_length=100)
    steps: tuple[WorkflowStep, ...] = Field(min_length=1, max_length=100)
    dependencies: tuple[WorkflowDependency, ...] = Field(max_length=200)

    @model_validator(mode="after")
    def acyclic(self):
        ids = {s.id for s in self.steps}
        ops = {(s.service, s.method, s.path) for s in self.steps}
        if len(ids) != len(self.steps) or len(ops) != len(self.steps):
            raise ValueError("Ambiguous workflow steps")
        pending = set(ids)
        edges = {(d.source, d.to) for d in self.dependencies}
        if any(a not in ids or b not in ids for a, b in edges):
            raise ValueError("Unknown workflow step")
        while pending:
            ready = {n for n in pending if not any(b == n and a in pending for a, b in edges)}
            if not ready:
                raise ValueError("Cyclic workflow")
            pending -= ready
        return self
