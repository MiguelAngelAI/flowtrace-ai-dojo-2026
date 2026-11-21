/* Generated from Python Pydantic DTOs. Run npm run schemas; do not edit. */

export type AnalysisId = string;
export type Completeness = "partial";
export type BusinessNamespace = string;
export type BusinessPointer = string | null;
export type SourceMethod = string;
export type SourcePath = string;
export type SourceService = string;
export type TargetMethod = string;
export type TargetPath = string;
export type TargetService = string;
/**
 * @maxItems 50
 */
export type CandidateRules = CandidateRule[];
export type CandidateWindowSeconds = number;
export type PropagatedParentRequests = boolean;
export type WorkflowSourceId = string | null;
export type EvidenceIds = string[];
export type Reason = string;
export type Scope = string;
export type Status = "pass" | "fail" | "not_evaluated" | "unsupported";
export type Checks = Coverage1[];
export type EventId = string;
export type Coverage = EventCoverage[];
export type EngineVersion = "0.3.0";
export type EventIds = string[];
export type Availability = "complete" | "partial" | "redacted" | "unavailable";
export type EvidenceId = string;
export type ExcerptSha256 = string;
export type InvestigationId = string;
export type Locator = string;
export type Revision = number;
export type SourceId = string;
export type SourceSha256 = string;
export type Evidence = EvidenceRef[];
export type AffectedEventIds = string[];
export type Category =
  | "contract_violation"
  | "unexpected_response"
  | "observed_failure"
  | "data_quality"
  | "expectation_conflict"
  | "insufficient_evidence"
  | "hypothesis";
export type AffectedEventId = string;
export type Category1 = "contract_violation" | "unexpected_response";
export type EpistemicStatus = "verified_fact";
export type Description = string;
/**
 * @minItems 1
 */
export type EvidenceIds1 = [string, ...string[]];
export type Pointer = string;
export type Id = string;
export type InstancePointer = string;
export type Keyword = string;
export type NextSteps = string[];
export type RuleId = string;
export type RuleVersion = "1";
export type SchemaPointer = string;
export type Severity = "error";
/**
 * @minItems 2
 */
export type SupportingEvidenceIds = [string, string, ...string[]];
export type Uncertainty = string[];
export type Scope1 = "schema_only";
export type Status1 = "not_tested";
export type Description1 = string;
export type EpistemicStatus1 = "verified_fact" | "inferred_hypothesis" | "unknown";
export type ExpectationEvidenceIds = string[];
export type Id1 = string;
export type ObservationEvidenceIds = string[];
export type RuleId1 = string;
export type Findings = ReasoningFinding[];
export type Assumptions = string[];
export type Certainty = "confirmed" | "inferred";
export type Id2 = string;
export type ReasonCode = string;
export type Relation = "request_response" | "parent_call" | "inferred_association";
export type Source = string;
/**
 * @minItems 2
 */
export type SupportingEvidenceIds1 = [string, string, ...string[]];
export type Target = string;
export type Edges = GraphEdge[];
/**
 * @minItems 1
 */
export type EventIds1 = [string, ...string[]];
/**
 * @minItems 1
 */
export type EvidenceIds2 = [string, ...string[]];
export type Id3 = string;
export type Kind = "observed_event";
export type Label = string;
export type Lane = "timed" | "unordered";
export type Service = string | null;
export type Timestamp = string | null;
export type Nodes = GraphNode[];
export type SchemaVersion = "1.0";
export type EventIds2 = string[];
export type EvidenceIds3 = string[];
export type Reason1 = string;
export type UnresolvedLinks = UnresolvedLink[];
export type InvestigationId1 = string;
export type Limitations = string[];
export type Mermaid = string;
export type Outcome = "issues_detected" | "no_issues_in_supported_checks" | "insufficient_evidence";
export type Revision1 = number;
export type SchemaVersion1 = "1.0";
export type End = string | null;
export type Environment = string | null;
export type IdentifierNamespace = string;
export type IdentifierValue = string;
export type Start = string | null;
export type TechnicalExplanation = string[];
/**
 * @minItems 1
 */
export type EvidenceIds4 = [string, ...string[]];
export type ObservedEventIds = string[];
export type Reason2 = string;
export type Status2 = "observed" | "expected_but_not_observed" | "not_applicable" | "unknown" | "conflict";
export type StepId = string;
export type Workflow = WorkflowState[];
export type Revision2 = number;
export type Description2 = string | null;
export type Name = string;
export type Error = string | null;
export type InvestigationId2 = string | null;
export type RequestId = string;
export type Revision3 = number | null;
export type SchemaVersion2 = "1.0";
export type BaseRevision = number;
export type ApiVersion = string;
export type Environment1 = string;
export type Service1 = string;
export type SourceId1 = string | null;
export type UploadId = string | null;
/**
 * @maxItems 100
 */
export type ContractSelections = ContractSelection[];
export type ApiVersion1 = string | null;
export type Environment2 = string | null;
export type Kind1 = "events_json" | "events_jsonl" | "openapi_json" | "http_example_json" | "workflow_json";
/**
 * @maxItems 100
 */
export type RedactPointers = string[];
export type Service2 = string | null;
export type UploadId1 = string;
/**
 * @maxItems 20
 */
export type Files = FileEntry[];
export type MappingProfile = "flowtrace-v1";
export type SchemaVersion3 = "1.0";
export type Ambiguous = boolean;
export type EventIds3 = string[];
export type Reasons = string[];
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "JsonValue".
 */
export type JsonValue = unknown;

export interface WebContracts {
  analysis: AnalysisResult;
  analysis_request: AnalysisRequest;
  create_case: CreateCase;
  envelope: Envelope;
  manifest: ImportManifest;
  transaction: TransactionEntry;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "AnalysisResult".
 */
export interface AnalysisResult {
  analysis_id: AnalysisId;
  completeness?: Completeness;
  config: CorrelationConfig;
  coverage: Coverage;
  engine_version?: EngineVersion;
  event_ids: EventIds;
  evidence: Evidence;
  findings: Findings;
  graph: InvestigationGraph;
  investigation_id: InvestigationId1;
  limitations?: Limitations;
  mermaid: Mermaid;
  outcome: Outcome;
  revision: Revision1;
  schema_version?: SchemaVersion1;
  selector: TransactionSelector;
  technical_explanation: TechnicalExplanation;
  workflow: Workflow;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "CorrelationConfig".
 */
export interface CorrelationConfig {
  business_namespace?: BusinessNamespace;
  business_pointer?: BusinessPointer;
  candidate_rules?: CandidateRules;
  candidate_window_seconds?: CandidateWindowSeconds;
  propagated_parent_requests?: PropagatedParentRequests;
  workflow_source_id?: WorkflowSourceId;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "CandidateRule".
 */
export interface CandidateRule {
  source_method: SourceMethod;
  source_path: SourcePath;
  source_service: SourceService;
  target_method: TargetMethod;
  target_path: TargetPath;
  target_service: TargetService;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "EventCoverage".
 */
export interface EventCoverage {
  checks: Checks;
  event_id: EventId;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "Coverage".
 */
export interface Coverage1 {
  evidence_ids: EvidenceIds;
  reason: Reason;
  scope?: Scope;
  status: Status;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "EvidenceRef".
 */
export interface EvidenceRef {
  availability?: Availability;
  evidence_id: EvidenceId;
  excerpt_sha256: ExcerptSha256;
  investigation_id: InvestigationId;
  locator: Locator;
  revision: Revision;
  source_id: SourceId;
  source_sha256: SourceSha256;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "ReasoningFinding".
 */
export interface ReasoningFinding {
  affected_event_ids: AffectedEventIds;
  category: Category;
  contract_detail?: Finding | null;
  description: Description1;
  epistemic_status: EpistemicStatus1;
  expectation_evidence_ids?: ExpectationEvidenceIds;
  id: Id1;
  observation_evidence_ids: ObservationEvidenceIds;
  rule_id: RuleId1;
  verification?: Verification1;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "Finding".
 */
export interface Finding {
  affected_event_id: AffectedEventId;
  category: Category1;
  epistemic_status?: EpistemicStatus;
  expected: Assertion;
  id: Id;
  instance_pointer: InstancePointer;
  keyword: Keyword;
  next_steps?: NextSteps;
  observed: Assertion;
  rule_id: RuleId;
  rule_version?: RuleVersion;
  schema_pointer: SchemaPointer;
  severity?: Severity;
  supporting_evidence_ids: SupportingEvidenceIds;
  uncertainty?: Uncertainty;
  verification?: Verification;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "Assertion".
 */
export interface Assertion {
  constraint?: {
    [k: string]: unknown;
  };
  description: Description;
  evidence_ids: EvidenceIds1;
  pointer: Pointer;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "Verification".
 */
export interface Verification {
  scope?: Scope1;
  status?: Status1;
}
export interface Verification1 {
  scope?: Scope1;
  status?: Status1;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "InvestigationGraph".
 */
export interface InvestigationGraph {
  edges: Edges;
  nodes: Nodes;
  schema_version?: SchemaVersion;
  unresolved_links: UnresolvedLinks;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "GraphEdge".
 */
export interface GraphEdge {
  assumptions?: Assumptions;
  certainty: Certainty;
  id: Id2;
  reason_code: ReasonCode;
  relation: Relation;
  source: Source;
  supporting_evidence_ids: SupportingEvidenceIds1;
  target: Target;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "GraphNode".
 */
export interface GraphNode {
  event_ids: EventIds1;
  evidence_ids: EvidenceIds2;
  id: Id3;
  kind?: Kind;
  label: Label;
  lane: Lane;
  service: Service;
  timestamp: Timestamp;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "UnresolvedLink".
 */
export interface UnresolvedLink {
  event_ids: EventIds2;
  evidence_ids: EvidenceIds3;
  reason: Reason1;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "TransactionSelector".
 */
export interface TransactionSelector {
  end?: End;
  environment: Environment;
  identifier_namespace: IdentifierNamespace;
  identifier_value: IdentifierValue;
  start?: Start;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "WorkflowState".
 */
export interface WorkflowState {
  evidence_ids: EvidenceIds4;
  observed_event_ids: ObservedEventIds;
  reason: Reason2;
  status: Status2;
  step_id: StepId;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "AnalysisRequest".
 */
export interface AnalysisRequest {
  config?: CorrelationConfig1;
  revision: Revision2;
  selector: TransactionSelector;
}
export interface CorrelationConfig1 {
  business_namespace?: BusinessNamespace;
  business_pointer?: BusinessPointer;
  candidate_rules?: CandidateRules;
  candidate_window_seconds?: CandidateWindowSeconds;
  propagated_parent_requests?: PropagatedParentRequests;
  workflow_source_id?: WorkflowSourceId;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "CreateCase".
 */
export interface CreateCase {
  description?: Description2;
  name: Name;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "Envelope".
 */
export interface Envelope {
  data?: {
    [k: string]: unknown;
  };
  error?: Error;
  investigation_id?: InvestigationId2;
  request_id: RequestId;
  revision?: Revision3;
  schema_version?: SchemaVersion2;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "ImportManifest".
 */
export interface ImportManifest {
  base_revision: BaseRevision;
  contract_selections?: ContractSelections;
  files?: Files;
  mapping_profile?: MappingProfile;
  schema_version?: SchemaVersion3;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "ContractSelection".
 */
export interface ContractSelection {
  api_version: ApiVersion;
  environment: Environment1;
  service: Service1;
  source_id?: SourceId1;
  upload_id?: UploadId;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "FileEntry".
 */
export interface FileEntry {
  api_version?: ApiVersion1;
  environment?: Environment2;
  kind: Kind1;
  redact_pointers?: RedactPointers;
  service?: Service2;
  upload_id: UploadId1;
}
/**
 * This interface was referenced by `WebContracts`'s JSON-Schema
 * via the `definition` "TransactionEntry".
 */
export interface TransactionEntry {
  ambiguous: Ambiguous;
  event_ids: EventIds3;
  reasons: Reasons;
  selector: TransactionSelector;
}
