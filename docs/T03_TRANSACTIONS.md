# T03 transaction reconstruction

Implemented on `codex/event-20261120` from accepted T02 `19d844f36d47a9357f54df21bfaca48300fefc60`. This adds a shared Python application service and pure typed engine. It adds no REST route, product MCP tool, UI, LLM call, target request executor or T04 feature. See [verification](T03_VERIFICATION.md).

## Application interface

`TransactionService(IntakeService(Store(path)))` exposes:

- `catalog(case_id, revision, config=CorrelationConfig())`: typed transaction entries, exact selectors, member event IDs, ambiguity reasons, unassigned records and excluded example IDs.
- `analyze(case_id, revision, selector, config=CorrelationConfig())`: typed `AnalysisResult` with immutable revision, exact selector/configuration, findings, per-event contract coverage, actual graph, workflow states, evidence, Mermaid and Technical explanation.

Callers supply an existing case/revision. Both methods are read-only: analysis is deterministically recomputed from the immutable T02 snapshot, not written to or cached in the database. T04 can expose this shared service later. Existing T01/T02 schemas, source bytes, revisions, API routes and dependency pins are unchanged.

`TransactionSelector` uses environment, identifier_namespace and identifier_value, with optional inclusive timezone-aware start/end bounds. Namespaces are `trace_id`, `request_id:<service>`, `event_id`, and explicitly configured `business:<namespace>`. A time-bounded selector excludes events with unavailable timestamps rather than inventing times. Unknown environments use source-local partitions and can only be selected by event ID. They never join unrelated unknown environments or named environments.

All entries are bounded by T02's maximum retained case size. There is no catalog HTTP pagination in T03. Analysis rejects selections above 200 source events with `LIMIT_EXCEEDED`; it does not silently truncate the graph. Empty/unknown selections produce `NOT_FOUND`. API authentication remains T02's responsibility; no public endpoint bypasses it in this task.

## Membership and explicit relationships

Matching trace identifiers within an environment establish recorded membership only. Request IDs are service-scoped. A configured business pointer reads a complete captured string from `/http/request/body/value/...`; no arbitrary attributes, guessed fields or hidden/redacted values participate. `business_namespace` identifies its meaning. Configured business grouping is a declared membership policy, not proof of causality. Example records never enter the observed graph or transaction membership.

Exact duplicate **identified** observations are coalesced into one observed node only when normalized fields and source partition match. The node retains every source event ID and evidence reference. Records without a request/span identifier remain separate observations. Equal timestamps do not establish duplicates, pairing or calls.

Confirmed request/response pairing requires the same service/environment, compatible observed method/path, equal attempt values, and either a shared request ID or shared trace/span identity. One missing attempt versus a known attempt is not guessed. Disagreeing nonmissing trace/span/request/parent identifiers veto pairing. A bipartite match must be unique on both sides; conflicting/duplicate response candidates remain unresolved. Exact duplicate observations do not multiply candidate calls.

Confirmed parent links require a unique compatible request observation with the referenced parent span in the same trace/environment. Parent-request propagation is disabled by default; enabling `propagated_parent_requests` explicitly declares that request IDs may be used across services. Multiple supplied parent identifiers must resolve to the same unique parent. Missing parents, conflicting business identities, impossible span reuse, cycles and conflicting traces connected through a trace-less bridge suppress the affected dependency links. Cycles are removed as a set rather than choosing an arbitrary edge.

Explicit compatible links can recover membership when trace IDs are absent. Inferred candidates never expand membership. Multiple root identities or incompatible configured business identities on one trace are reported as `ambiguous_reused_trace`; separately identified attempts of the same root operation are retained as retries. A trace collision cannot silently become a single coherent business transaction.

Contradictory witnesses outside the chosen member set remain in unresolved diagnostics with same-case/revision evidence, without becoming graph nodes or transaction members. Conflict suppression is relationship-specific: an unknown parent does not automatically invalidate an otherwise sound request/response pair. Time bounds constrain witnesses as well. A narrower view cannot reinstate an edge contested by an excluded witness.

## Inferred candidates

`CorrelationConfig.candidate_rules` explicitly lists source/target service, method and observed path; at most 50 rules. `business_pointer` and namespace must also be configured. A candidate requires the same available business key, compatible known traces/environment, both timestamps and an absolute difference within the recorded `candidate_window_seconds` (default 2.0, allowed 0–30). No timestamp correction/skew estimation is applied. A child with explicit parent metadata is not assigned a fallback guess.

Exactly one compatible candidate yields `inferred_association`, dashed Mermaid, `inferred_hypothesis` and explicit assumptions. Several candidates produce an unresolved alternatives record; no nearest-time winner is chosen. Time proximity alone produces no relationship. These rules never promote a candidate to confirmed causality or fix verification.

## Contracts, workflow and findings

Contract selection uses the exact T02 revision and service/environment/API-version binding. Unresolved applicable contracts emit `expectation_conflict` with references to all competing sources and skip contested validation. Missing version/binding remains unknown rather than guessing. Existing T01 matching retains exact-path precedence, ambiguous-template unknowns, dialect behavior, unsupported-schema coverage and unavailable-body semantics. Every contract finding preserves original observation and component-schema locators. Coalesced observations retain all observation references without multiplying a finding.

An observed HTTP status >=400 is a verified observation, not automatically a contract violation or proof of an upstream defect. Contract violations, observed errors, expectation conflicts, data-quality ambiguity, insufficient evidence and inferred hypotheses have distinct typed categories. All fix verification remains `not_tested`. Output always declares partial completeness because body validation does not cover the entire transaction or HTTP parameter semantics.

One applicable workflow is evaluated automatically; several require explicit `workflow_source_id` selection. Cross-case/revision or wrong-environment workflow IDs are rejected. Steps match declared service/method/path templates; multiple matching steps are a conflict. Workflow declarations never create observed nodes or causal edges. Actual nodes exist only for source observations.

States distinguish `observed`, `expected_but_not_observed`, `not_applicable`, `unknown`, and `conflict`. Incoming dependencies are conjunctive. `always` requires an observed prerequisite; `source_response_2xx` uses only uniquely paired responses. All known prerequisite attempts successful means true; all known failures means false; missing, ambiguous or mixed retry outcomes mean unknown. An inapplicable prerequisite propagates inapplicability. Ambiguous reused-trace membership prevents a definite workflow conclusion.

For the payment example, a known failed payment makes conditional inventory not applicable. No independent missing/failed-inventory finding is created. If payment response is missing, inventory expectation is unknown. If payment succeeded but inventory is absent, the result says expected but not observed, with unknown epistemic status; it does not claim inventory never ran or failed. An observed successor despite a false prerequisite is a conflict. Each step and finding cites its own `/steps/index` expectation plus relevant workflow/observation evidence; distinct missing steps cannot share a finding identity accidentally.

## Portable graph and Technical explanation

Pydantic DTOs in `domain/transactions.py` own the output contract. Every node is `observed_event` with one or more real source event/evidence IDs; every edge references existing nodes and observation evidence. The graph carries unresolved alternatives separately. Known UTC timestamps determine presentation order, with stable IDs as tiebreakers; unavailable timestamps use an unordered lane. Presentation order is not a causal assertion.

Mermaid emits only generated opaque node IDs and fixed relation syntax. Untrusted labels are capped at 120 source characters; characters outside a small ASCII text alphabet become visible `uXXXX` codepoint escapes. This avoids introducing quotes, newlines, HTML, entity decoding, directives or executable links. The full sanitized label remains ordinary JSON data in the graph and must still be escaped by a future UI. Tests verify structural node/edge correspondence and hostile label exclusion; visual browser rendering is not claimed.

Technical explanation templates summarize observations, confirmed versus inferred links, immutable expectations, specific findings and their observation/schema pointers, evidence IDs, uncertainty, next evidence and `not_tested` verification. They do not infer root cause from service names, scenario IDs, filenames, timestamps or model output. No engine module reads test oracle files.

## Deliberate limits

This is finite evidence reconstruction, not distributed tracing, a workflow executor or a production diagnosis guarantee. Identifier propagation and operator-declared business rules can be incomplete or wrong; evidence digests do not prove authenticity. Business mapping supports one explicit complete-body string pointer; no automatic alias/error/attribute mapping is added. Retry outcomes are conservatively unknown when mixed; no latest-attempt assumption. Request/response method/path conflicts and unknown attempts are not repaired. Header/query/path parameter validation stays outside the inherited T01 body profile. Missing API version is not guessed. No clock-skew correction, performance benchmark, persistent analysis cache, full release gate, UI rendering or product MCP integration is claimed by T03.
