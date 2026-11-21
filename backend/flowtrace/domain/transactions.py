"""Typed T03 results and explicit correlation configuration; no I/O."""
from datetime import datetime
from typing import Literal
from pydantic import Field, model_validator
from flowtrace.domain.models import Model, EvidenceRef, Finding, Coverage, Verification


class TransactionSelector(Model):
    environment: str | None
    identifier_namespace: str
    identifier_value: str = Field(min_length=1, max_length=256)
    start: str | None = None
    end: str | None = None

    @model_validator(mode="after")
    def interval(self):
        instants = []
        for value in (self.start, self.end):
            if value is not None:
                dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
                if dt.tzinfo is None:
                    raise ValueError("Selection bounds require timezone")
                instants.append(dt)
        if len(instants) == 2 and instants[0] > instants[1]:
            raise ValueError("Reversed interval")
        return self


class CandidateRule(Model):
    source_service: str
    source_method: str
    source_path: str
    target_service: str
    target_method: str
    target_path: str


class CorrelationConfig(Model):
    business_namespace: str = Field(default="business", min_length=1, max_length=100)
    business_pointer: str | None = Field(default=None, max_length=1000)
    propagated_parent_requests: bool = False
    candidate_rules: tuple[CandidateRule, ...] = Field(default=(), max_length=50)
    candidate_window_seconds: float = Field(default=2.0, ge=0, le=30)
    workflow_source_id: str | None = None


class GraphNode(Model):
    id: str
    kind: Literal["observed_event"] = "observed_event"
    event_ids: tuple[str, ...] = Field(min_length=1)
    label: str
    service: str | None
    timestamp: str | None
    lane: Literal["timed", "unordered"]
    evidence_ids: tuple[str, ...] = Field(min_length=1)


class GraphEdge(Model):
    id: str
    source: str
    target: str
    relation: Literal["request_response", "parent_call", "inferred_association"]
    certainty: Literal["confirmed", "inferred"]
    reason_code: str
    supporting_evidence_ids: tuple[str, ...] = Field(min_length=2)
    assumptions: tuple[str, ...] = ()


class UnresolvedLink(Model):
    reason: str
    event_ids: tuple[str, ...]
    evidence_ids: tuple[str, ...]


class InvestigationGraph(Model):
    schema_version: Literal["1.0"] = "1.0"
    nodes: tuple[GraphNode, ...]
    edges: tuple[GraphEdge, ...]
    unresolved_links: tuple[UnresolvedLink, ...]


class TransactionEntry(Model):
    selector: TransactionSelector
    event_ids: tuple[str, ...]
    ambiguous: bool
    reasons: tuple[str, ...]


class TransactionCatalog(Model):
    investigation_id: str
    revision: int
    entries: tuple[TransactionEntry, ...]
    unassigned_event_ids: tuple[str, ...]
    excluded_example_ids: tuple[str, ...]


class ReasoningFinding(Model):
    id: str
    category: Literal["contract_violation", "unexpected_response", "observed_failure", "data_quality", "expectation_conflict", "insufficient_evidence", "hypothesis"]
    rule_id: str
    description: str
    affected_event_ids: tuple[str, ...]
    observation_evidence_ids: tuple[str, ...]
    expectation_evidence_ids: tuple[str, ...] = ()
    epistemic_status: Literal["verified_fact", "inferred_hypothesis", "unknown"]
    verification: Verification = Verification()
    contract_detail: Finding | None = None


class WorkflowState(Model):
    step_id: str
    status: Literal["observed", "expected_but_not_observed", "not_applicable", "unknown", "conflict"]
    reason: str
    observed_event_ids: tuple[str, ...]
    evidence_ids: tuple[str, ...] = Field(min_length=1)


class EventCoverage(Model):
    event_id: str
    checks: tuple[Coverage, ...]


class AnalysisResult(Model):
    schema_version: Literal["1.0"] = "1.0"
    engine_version: Literal["0.3.0"] = "0.3.0"
    analysis_id: str
    investigation_id: str
    revision: int
    selector: TransactionSelector
    config: CorrelationConfig
    outcome: Literal["issues_detected", "no_issues_in_supported_checks", "insufficient_evidence"]
    completeness: Literal["partial"] = "partial"
    event_ids: tuple[str, ...]
    findings: tuple[ReasoningFinding, ...]
    coverage: tuple[EventCoverage, ...]
    graph: InvestigationGraph
    workflow: tuple[WorkflowState, ...]
    evidence: tuple[EvidenceRef, ...]
    mermaid: str
    technical_explanation: tuple[str, ...]
    limitations: tuple[str, ...] = (
        "Imported observations do not establish authenticity or capture completeness.",
        "Shared identifiers establish membership, not causality; time is presentation only.",
        "Missing observations do not prove a service was never invoked or failed.",
        "Fix verification remains not_tested; no target code or requests were executed.",
        "Only T01 body validation is evaluated; parameter serialization remains unsupported.",
    )
