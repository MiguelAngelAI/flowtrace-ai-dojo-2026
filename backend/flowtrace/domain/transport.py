"""Shared transport DTOs; no storage or SDK dependency."""
from typing import Literal
from pydantic import Field, JsonValue, model_validator, ConfigDict, field_validator
from flowtrace.domain.models import Model
from flowtrace.domain.transactions import TransactionSelector, CorrelationConfig

class Envelope(Model):
    schema_version: Literal["1.0"] = "1.0"
    request_id: str
    investigation_id: str | None = None
    revision: int | None = None
    data: JsonValue = None
    error: str | None = None

class AnalysisRequest(Model):
    revision: int = Field(ge=0)
    selector: TransactionSelector
    config: CorrelationConfig = CorrelationConfig()

class LoadRequest(Model):
    model_config = ConfigDict(json_schema_extra={"oneOf":[{"required":["investigation_id"],"properties":{"investigation_id":{"type":"string"},"bundle_id":{"type":"null"}}},{"required":["bundle_id"],"properties":{"bundle_id":{"type":"string"},"investigation_id":{"type":"null"},"revision":{"type":"null"},"catalog":{"type":"null"},"cursor":{"type":"null"}}}]})
    investigation_id: str | None = Field(default=None, pattern=r"^[0-9a-f]{32}$")
    bundle_id: str | None = Field(default=None, pattern=r"^[a-z0-9_-]{1,64}$")
    revision: int | None = Field(default=None, ge=0)
    catalog: Literal["transactions", "operations"] | None = None
    cursor: str | None = Field(default=None, max_length=2048)
    limit: int = Field(default=50, ge=1, le=200)

    @model_validator(mode="after")
    def exclusive(self):
        if (self.investigation_id is None)==(self.bundle_id is None):raise ValueError("Choose one source")
        if self.bundle_id and (self.revision is not None or self.catalog or self.cursor):raise ValueError("Bundle cannot carry revision or cursor")
        if self.cursor and (not self.catalog or self.revision is None):raise ValueError("Cursor requires catalog and revision")
        return self

class WireConfig(CorrelationConfig):
    @field_validator("candidate_rules", mode="before")
    @classmethod
    def array_input(cls,value):
        return tuple(value) if isinstance(value,list) else value

class InvestigateRequest(AnalysisRequest):
    config: WireConfig = WireConfig()
    investigation_id: str = Field(pattern=r"^[0-9a-f]{32}$")

class EvidenceRequest(Model):
    investigation_id: str = Field(pattern=r"^[0-9a-f]{32}$")
    revision: int = Field(ge=0)
    evidence_ids: tuple[str, ...] = Field(min_length=1, max_length=50)

    @field_validator("evidence_ids", mode="before")
    @classmethod
    def array_input(cls,value):
        return tuple(value) if isinstance(value,list) else value
