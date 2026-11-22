# Investigation Engine Specification

**T07 release correction:** OpenAPI `default` is retained as a non-executed
annotation. Contract intake validates document structure but does not execute
payload assertions against default values; unsupported assertions such as
`pattern` remain explicit insufficient coverage. Defaults never fill missing
observations or establish a successful check. Path templates use non-backtracking
segment matching with nonempty placeholders. Request-scoped contract preparation
may be reused for identical case/revision/source/binding/bytes; every event's
payload checks, findings and provenance still execute. No analysis result is
cached across requests. See [release verification](T07_RELEASE_READINESS.md).

**T03 event update:** [actual reconstruction semantics](T03_TRANSACTIONS.md) implement transaction selection, conservative identifier relationships, explicit candidate configuration, conditional workflow states and typed evidence-backed results. Unknown bindings, conflicting witnesses and missing observations remain explicit; request/header/query parameter validation stays outside the inherited T01 body profile. `domain/transactions.py` owns the implemented result DTOs.

**T02 event update:** [implemented intake mapping](T02_INTAKE.md) adds strict manifests, normalized stored events, redaction, source/record locators, revisioned selection and persisted evidence. The one-profile supported fields and deferred mapping fields are explicit there. Single-operation T01 projections retain persisted provenance; transaction correlation remains T03.

**T01 implementation profile, 2026-11-20:** [actual foundation and limitations](T01_FOUNDATION_RECORD.md) now implement the one-operation body slice of this specification. `backend/flowtrace/domain/models.py` owns the strict DTOs. `OperationAnalysis` is deliberately narrower than the future transaction-wide `AnalysisResult` below: no graph, workflow or transaction correlation is claimed. `JsonDocument` holds immutable supplied bytes and declared case/revision/service/environment bindings; source-byte and excerpt digests plus RFC 6901 locators support verifiable evidence. Capture/event IDs are derived by the adapter, not accepted as trusted input evidence claims.

The T01 input envelope has `event_type`, explicit `direction`, and optional `http` with `method`, service-relative `path`, and request/response `body` captures (response also carries status). Captures accept the specified states; only `present` has a `value`, including null. The generated schema enforces this distinction. Result events are summaries with evidence references, not raw payload copies. Partially redacted bodies skip validation conservatively. Directional required/readOnly/writeOnly checks are tested in both dialects; unsupported schemas never claim a pass. Full source/import/event fields and transaction DTOs below remain the design for later scoped tasks.

Status: design only, 2026-11-15. All example records below are illustrative planned inputs/outputs, not results of executed software. Schema version: `1.0`. Python/Pydantic is the implementation source of truth once T01 creates models; changes to those models must update this document and schema compatibility tests.

## Core invariants

1. An observed fact is attributable to an immutable source locator. Expected behavior has a separate source and applicability scope.
2. Transaction membership is not proof of a causal edge. A contract is not a business workflow. A successful HTTP status is not proof of business success.
3. Missing, redacted, truncated, unsupported, and explicitly null values are distinct. Unknown is not false or valid.
4. No finding or graph renderer can invent evidence, events, endpoints, execution, or verified fixes.
5. The same sanitized inputs, bindings, selector, and engine/rule versions produce the same semantic analysis. LLM output cannot alter the engine's findings.

## Import envelope and supported inputs

`ImportManifest` contains `schema_version`, file entries (`upload_id`, `kind`, optional service/environment/version binding), and a named mapping profile. Accepted kinds are `events_json`, `events_jsonl`, `openapi_json`, `workflow_json`, and `http_example_json`. Examples use the same HTTP observation structure as events with `event_type=example`; they are not automatically treated as executed traffic.

T00.5 clarification: imports also carry `base_revision` and optional `contract_selections` with service/environment/API-version keys and exactly one existing source ID or incoming upload ID. Selection-only requests are permitted; selections and normalized inputs commit atomically into a new revision. See [ARCHITECTURE.md](ARCHITECTURE.md) for validation, conflict and idempotency semantics. This closes a planning gap; no implementation is implied.

P0 mapping profile `flowtrace-v1` reads documented keys from synthetic service logs. A fixed alias profile may map `timestamp`/`ts`, `service`/`service_name`, and `trace_id`/`correlation_id`, but ambiguous aliases must produce an import warning and retain the conflict. No LLM mapping or automatic flattening. Arbitrary JSON logs are not universally understood: unrecognized records retain a locator and import diagnostic; accepted partially recognized events expose missing fields. Raw arrays and one object per JSONL line are supported; nested log envelopes, multiline JSONL, XML, YAML, and compressed files are not.

## Canonical models

Notation: required fields are marked **R**; everything else is optional or has the stated default. JSON missing is distinct from JSON null. Internal metadata may be required even when source fields are absent.

### Investigation and source

| Model | Fields |
|---|---|
| Investigation | **R** `id`, `schema_version`, `name`, `created_at` (UTC), `revision`; optional description; source IDs; selected contract bindings; workflow IDs |
| Source | **R** `id`, `investigation_id`, `revision_added`, `kind`, `display_name`, `original_sha256`, `sanitized_sha256`, `imported_at`, `mapping_version`, `redaction_policy_version`; optional service, environment, declared API version, user-declared capture start/end/completeness; accepted/rejected counts |
| EvidenceRef | **R** `evidence_id`, `source_id`, `locator`; optional JSON pointer to a field, excerpt digest; `redacted_paths` default empty; `availability` enum `complete`, `partial`, `redacted`, `unavailable` |

Locator variants: JSONL one-based line number plus field pointer; JSON array index plus pointer; OpenAPI/workflow document JSON pointer; P1 repository relative path, file digest, one-based line range. Original hashes remain case-private and are not put in public exports by default. Sanitized excerpts maintain locators even when values are removed. User assertions about capture completeness are evidence declarations, not proof that the capture was complete.

### CanonicalEvent

| Field | Type/default and semantics |
|---|---|
| `id`, `investigation_id`, `schema_version`, `source_evidence` | **R** opaque ID, case ID, `1.0`, nonempty EvidenceRef list |
| `event_type` | **R** normalized enum: `request`, `response`, `log`, `span`, `example`, `unknown`; use unknown when absent |
| `timestamp` | RFC3339 UTC instant or absent; retain `timestamp_raw` and `timestamp_quality=exact/assumed_zone/invalid/missing`. No assumed local timezone unless operator configured it. |
| `service` | Object with optional name, instance, environment, version. Missing identity remains unknown; import binding is labeled `declared`, not observed. |
| `trace_id`, `span_id`, `parent_span_id` | Optional normalized strings; preserve original spelling/value. Validate known formats only when the mapping declares such a format. Reject placeholder empty/zero IDs for correlation. |
| `correlation_ids` | List of `{namespace,value,source_pointer}`; namespace prevents joining unrelated order/request identifiers. |
| `request_id`, `parent_request_id`, `attempt` | Optional strings/integer; request IDs are normally service-scoped; explicit propagation policy may widen scope. |
| `http` | Optional HTTPObservation below |
| `error` | Optional `{code,type,message,stack_excerpt}` sanitized; an error message is an observation, not verified cause |
| `attributes` | Bounded allowlisted nonsecret scalars, e.g. order_id; not a catch-all copy of arbitrary raw data |
| `quality_flags` | List such as `missing_timestamp`, `conflicting_ids`, `truncated_body`, `duplicate_observation`, `unbound_service` |

Stable event IDs derive from case-local source identity and locator, not timestamps. Reimporting identical file bytes with identical bindings is idempotent. Different sources with equal content may be duplicate observations: preserve both references but do not count them as additional calls without distinct attempt/request evidence.

### HTTPObservation and captured values

`HTTPObservation` has optional `method`, `path` (without query), `route_template`, `operation_id`, `request`, and `response`. The source of a route template is recorded; do not mistake a concrete path for a declared template. `operation_id` is namespaced by service and contract revision, never globally trusted from a log.

`request` has optional query/header multimaps and body capture; `response` has optional integer status, headers, and body capture. Header keys compare case-insensitively and values retain multiplicity. `body` is a `CapturedValue`:

```json
{
  "state": "present",
  "media_type": "application/json",
  "value": {"order_id": "o-17", "amount": 1250},
  "redacted_paths": [],
  "evidence_id": "ev-pay-request"
}
```

States: `present`, `not_captured`, `absent_on_wire`, `redacted`, `truncated`, `unparseable`. The `value` key is present only when a value was captured, including literal JSON null. `present` with `{}` allows a missing-required-field finding; `not_captured` does not. A redacted subtree can still permit checking unaffected properties, but not its hidden value. Header/query captures have analogous `capture_state`; absent entries are provably missing only in a declared complete capture. A missing event HTTP object is legal.

### OperationDefinition

Required: operation key `(service_binding, contract_source_id, method, path_template)`, provenance pointer, support/coverage status. Optional: operationId, summary, requestBody/media types, parameter schemas and required flags, response status-to-schema mapping, auth requirements, server candidates, repository references. Server candidates remain unverified destinations. Security requirements describe authentication configuration, not a usable credential.

Supported discovery source P0 is imported OpenAPI. P1 is read-only Python AST for FastAPI. FastAPI can generate an [OpenAPI description of its routes](https://fastapi.tiangolo.com/how-to/extending-openapi/), but FlowTrace must not import an untrusted repository to invoke that capability. Users can supply a separately generated contract; the engine treats that file as an explicit input.

### Finding

| Required field | Meaning |
|---|---|
| `id`, `rule_id`, `rule_version` | Stable within semantic analysis, based on rule + affected operation/events + expectation pointer; never on a narrative string |
| `category` | `contract_violation`, `unexpected_response`, `flow_deviation`, `payload_difference`, `data_quality`, `hypothesis`, `insufficient_evidence`, `expectation_conflict` |
| `severity` | `info`, `warning`, `error`; impact priority, separate from certainty |
| `observed` | Structured assertion and observation evidence IDs |
| `expected` | Assertion, source kind, source evidence IDs, applicability, or explicit `not_established` with reason |
| `affected` | Service/operation/event IDs; unknown fields are explicit |
| `supporting_evidence_ids` | Union of relevant observation and expectation references; nonempty for asserted findings |
| `epistemic_status` | `verified_fact`, `inferred_hypothesis`, `unknown` |
| `uncertainty` | Reasons, assumptions, alternatives, missing evidence; no fabricated numerical probability |
| `next_steps` | Ordered actionable instructions with target evidence/code location only if known |
| `verification` | Status, scope, and optional verification-run reference; defaults `not_tested` |

`verified_fact` means a reproducible rule establishes a narrow assertion from the supplied evidence, e.g. “captured request lacks a contract-required property.” It does not mean that the evidence is authentic, the whole transaction is understood, or a fix is verified. If no applicable expectation exists, emit an unknown/coverage result instead of inventing a finding with a false expected value.

`VerificationRecord` requires `run_id`, `started_at`, `finished_at`, `environment_id`, `operation_or_test`, `input_digest`, `code_revision_or_digest`, expected assertions, observed assertions, outcome, and output evidence references. Statuses: `not_tested`, `passed`, `failed`, `inconclusive`. Scope: `schema_only`, `single_operation`, `integration_flow`, or `production` (production disallowed in MVP). Imported text claiming a pass has trust classification `unverified_external_report`, not a trusted local run record. A trusted demo harness records real assertions and exit status. Passing a modified payload against a schema only earns `passed/schema_only`; it cannot verify a code correction.

P0 deliberately separates the developer's executed test report from the application's verification authority. The harness runs the services, imports their observations through normal REST routes, and writes a local verification report containing returned case/revision IDs and source digests. Show that report and actual test output alongside the UI in the demo. The web/MCP import interfaces cannot promote uploaded reports to a verified badge; imported findings retain `not_tested` for fix verification. A new analysis of the corrected observations can independently show that supported checks pass. This is sufficient to demonstrate an actually tested local correction without creating a privileged execution endpoint. In-app trusted run attachment and `verification_runs` persistence are deferred until a separately gated executor exists.

### AnalysisResult

Required: schema version, analysis ID, case/revision, exact transaction selector, engine/rule versions, event IDs, findings, unknowns, graph, coverage, technical explanation. `outcome` is `issues_detected`, `no_issues_in_supported_checks`, or `insufficient_evidence`; `completeness` is `complete_for_declared_scope` or `partial`. A proven violation may coexist with partial coverage. Include limitations in both UI and MCP results.

Coverage lists each attempted check with status `pass`, `fail`, `not_evaluated`, or `unsupported`, reason, scope, and evidence. Overall “no issues” requires at least one evaluated check and no failed check; it still reports all omissions. With zero evaluable checks, use insufficient evidence. No success percentages from missing checks.

## Deterministic correlation

Transaction selection is explicit: `(environment, identifier_namespace, identifier_value)` with an optional time interval; unknown environments use a case-local declared partition, never a join across named environments. Each event belongs to zero or more candidate groups until disambiguated.

1. **Normalize without repairing identifiers.** Preserve conflicting trace IDs. Normalize known casing/whitespace rules only. Do not fuzzy-match IDs.
2. **Group membership.** Equal trace ID within the same environment and source binding establishes recorded membership. A declared propagated correlation namespace may do the same. This does not establish event order or service calls.
3. **Pair request and response.** Match within service/environment on request ID plus attempt, or the same trace/span identity. Require a unique compatible pair; status and time alone cannot disambiguate retries. Unmatched responses remain visible.
4. **Explicit dependency edges.** A unique compatible parent span or declared propagated parent-request relationship can support a confirmed dependency. References must resolve inside the selected transaction and scope. Flag incompatible parents, cycles, or impossible ID reuse; suppress the contested confirmed edge.
5. **Candidate inference.** An equal configured business key plus compatible known operations and timestamps within a default 2-second window may produce an inferred association if exactly one candidate exists and there are no conflicting explicit IDs. The window and any clock-skew tolerance are recorded configuration, never hidden defaults. This association is not used to prove downstream causation. Multiple candidates remain unresolved.
6. **Presentation order.** Sort valid timestamps, then source locator as a stable tiebreaker. Show missing timestamps in a separate unordered lane. Time order is not a causal edge; clocks can disagree.

No trace ID: an explicit unique parent/request link can still connect evidence; otherwise display standalone events or inferred associations with reasons. Conflicting IDs: retain separate candidate groups and emit a data-quality notice. Reused trace IDs that contain conflicting root/order identities become ambiguous, not silently merged into one business transaction. Shared trace IDs across environments stay separate.

Do not synthesize Inventory or Shipping nodes because they appear in a workflow. Observed graph nodes must have observation references. An expected-but-unobserved node belongs only to the expected graph and means “not observed,” not “never happened.” Correlation tests report confirmed-edge precision and supported-edge recall separately from candidate associations.

## Expected behavior and source precedence

Choose applicability first: service, environment, API version, operation, and relevant capture interval. If version is unavailable, use an operator-selected contract with an explicit assumption. If two applicable contracts disagree and neither is selected, return `expectation_conflict` and skip the contested validation.

Use complementary sources, not a simplistic universal ranking:

| Source | What it can establish | What it cannot establish |
|---|---|---|
| Selected OpenAPI contract | Operation shape, declared parameters, payload and response constraints | Complete business workflow, side effects actually executed, source deployment identity |
| Explicit workflow declaration | Author-declared sequence/conditions and expected participating operations | That an unobserved step did not occur |
| Read-only repository code | A static route/model or control-flow clue in a specific file snapshot | That this exact code was deployed or that a branch ran |
| Successful baseline | One previously observed shape/path with a known result | A universal required behavior or correctness of all similar transactions |

OpenAPI defines API surface and schema information; the [specification](https://spec.openapis.org/oas/v3.1.1.html) does not supply a complete business execution history. Preserve expectation provenance and conflict instead of silently replacing a contract with a baseline.

P0 workflow format is a small JSON declaration, not a workflow engine:

```json
{
  "schema_version": "1.0",
  "workflow_id": "checkout-v1",
  "environment": "demo",
  "steps": [
    {"id": "order", "service": "orders", "method": "POST", "path": "/orders"},
    {"id": "pay", "service": "payments", "method": "POST", "path": "/payments"},
    {"id": "reserve", "service": "inventory", "method": "POST", "path": "/reservations"}
  ],
  "dependencies": [
    {"from": "order", "to": "pay", "when": "always"},
    {"from": "pay", "to": "reserve", "when": "source_response_2xx"}
  ]
}
```

P0 supports only acyclic declarations and the two conditions shown. One operation matches at most one workflow step; repeated/retry instances keep separate event identities. Conditions with unknown responses are unknown; false conditions make successor expectations not applicable. No scripts, arbitrary predicates, timing SLAs, loops, or inferred compensations. Orders' response may occur after Payments/Inventory: dependencies express invocation prerequisites, not “all parent events precede all child events.” With no workflow, show contract expectations only.

## Contract matching and validation

1. Validate the imported document and select its OAS 3.0.x or 3.1.x dialect. P0 accepts these versions in JSON within the support profile below; reject other OAS versions. Do not claim full OpenAPI conformance.
2. Bind by service/environment and selected contract. Match method and normalized path; exact paths beat templates. Ambiguous template matches produce unknown. Do not match a response to the wrong retry.
3. Resolve internal fragment references only with cycle/depth limits. A rejected external reference invalidates the affected contract import; no network access occurs.
4. For captured JSON bodies, validate with the correct dialect and request/response direction. OAS 3.0 `nullable` and 3.1 type unions must use their respective validator semantics. Test `readOnly`/`writeOnly` handling with both dialects. No implicit string-to-number conversion in body data.
5. Report each violation with instance pointer, schema pointer, keyword, expected constraint, and sanitized observed value. Deduplicate the same logical violation across request/response log copies without dropping evidence.
6. Match response definitions by exact status, then supported class wildcard such as `2XX`, then `default`. A covered non-2xx response is not automatically a contract violation. It may still be a factual transaction failure with an application error code. An uncovered status is an `unexpected_response` only with the selected applicable contract.
7. P0 presents observed payloads and their contract expectations for inspection. Automatic cross-run payload comparison is P1: compare only when a user-selected baseline identifies comparable operations/fields, with an explicit ignore list for volatile paths. Structural differences are observations; they are not errors unless an established expectation requires equality or a value. No heuristic field mapping or scripted workflow transform is included.

P0 payload keyword profile: `type`, `properties`, `required`, `items`, `enum`, `minimum`, `maximum`, `minLength`, `maxLength`, `additionalProperties`, internal `$ref`, dialect-specific nullability, request/response `readOnly`/`writeOnly`. Metadata/annotation keys (`title`, `description`, `example(s)`, `default`, `deprecated`) do not assert constraints. `format`, compositions (`allOf`/`oneOf`/`anyOf`), discriminators, patterns, conditionals, custom dialects and other assertion keywords are unsupported initially. Detect these before validation and mark affected schemas/checks unsupported; do not silently ignore them and claim a pass. Use unrelated supported schemas normally.

P0 parameter checks cover required presence and string type/enum for completely captured scalar headers/query/path parameters. Path values are strings before any explicit schema conversion; numeric, array/object, cookie, style/explode, multipart, binary, and form serialization checks are marked unsupported. Request/response examples may be inspected and validated but are labeled examples, not executed events. A missing Content-Type may use an explicitly declared source media type; otherwise media-type-specific checks remain unknown.

The deliberately narrow profile trades breadth for trustworthy tests within three days. Widen it only with paired valid/invalid fixtures and measured remaining time. A partially redacted body can establish that an unrelated required key is missing if completeness is known, but cannot validate secret values or whole-object constraints affected by redaction.

## Diagnosis pipeline and explanations

`parse → normalize/redact → bind expectations → select/group → correlate → validate → compare → emit findings/unknowns → project graph → explain`.

Rules are small pure functions over typed inputs. Example rule `REQ_REQUIRED_FIELD` emits a fact when a complete body lacks a required property. A separate hypothesis may suggest a producer mapping omission; it must cite the observed downstream request and state that code/deployment evidence is still needed. Do not label the hypothesis “root cause verified.” If an error response explicitly identifies the missing field, it supports the immediate rejection explanation, not the upstream code defect.

Technical explanation template: observation → expectation with source → supported consequence → limitations/alternatives → next evidence/test → verification status. P1 Beginner explains terminology; Expert adds pointers, matching decisions, and rule details. All views render the same assertion IDs. Future LLM narration must return cited finding IDs, be visually labeled AI-generated, and fall back to deterministic text on unsupported assertions. No external model call is needed in P0.

## Normalized graph and projections

`InvestigationGraph` has `schema_version`, `transaction_key`, `nodes`, `edges`, `unresolved_links`, and optional `expected_nodes`/`expected_edges` for P1. It is independent of React Flow and Mermaid.

Node fields: `id`, `kind=observed_event/expected_step`, optional service/operation/event ID, label, observation/expectation evidence IDs, associated finding IDs, and display status. An observed node requires an event ID; an expected node requires workflow evidence and cannot claim observed status.

Edge fields: `id`, `source`, `target`, `relation=request_response/parent_call/inferred_association/workflow_dependency`, `certainty=confirmed/inferred/declared`, `reason_code`, supporting evidence IDs, and assumptions. Shared trace membership is represented on nodes/group metadata, not a complete mesh of edges.

React Flow adapter maps IDs and selected metadata to nodes/edges; deterministic service columns plus event order choose positions. Solid edges mean supported observed relationships; dashed edges mean inferred associations; declared expected edges have a distinct labeled style. An event list provides the same evidence access. Clicking a node, edge, or finding resolves evidence through the case/revision endpoint.

Mermaid projection uses generated safe IDs, escaped text labels, `flowchart LR`, and explicit uncertainty labels; it must never include HTML, executable links, secrets, or raw source strings as syntax. P0 tests the text projection and includes it in analysis output; UI uses React Flow. Limit labels to a short sanitized excerpt and retain detail in the inspector. Compare node/edge IDs and semantics across both projections in tests, not pixel layouts.

## Known limits

No guarantee of causal reconstruction without propagation identifiers. No automatic correction for clock drift. No assumption that an exported code snapshot matches production. No inference of absent bodies from logging gaps. No exhaustive OAS support, universal AST discovery, tracing backend, continuous ingestion, model-independent narration accuracy, or production verification. These limits are part of the output contract and must remain visible in the demo.
