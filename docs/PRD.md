# FlowTrace AI — Product Requirements

Status: proposed implementation baseline, originally 2026-11-15 (America/Costa_Rica). FlowTrace AI is a temporary name. This document describes planned behavior; no application is included on main. Pre-event T01 work exists separately and is disclosed in [HACKATHON_PROGRESS.md](../HACKATHON_PROGRESS.md).

## Product promise

**Trace it. Understand it. Fix it.** Help a support or integration engineer turn a bounded set of API evidence into a reproducible explanation: what was observed, which expectation it violates, what is uncertain, and what test could establish a correction.

The initial product is a local investigation workspace with an MCP interface. It is intended for a single operator investigating exported evidence, not for continuous production monitoring. The engine parses and validates evidence deterministically. An AI client can use its structured MCP results to explain or explore a case. The independent web interface remains useful without an AI account or model connection.

## Users and buying hypothesis

The primary user is an L2/L3 technical support or integration engineer at a small B2B software provider who receives customer API failures but lacks a complete observability environment. L1 analysts need understandable escalation evidence; developers and QA need precise operations, payload differences, and repeatable tests. Technical operations teams are secondary users.

The proposed buyer is the support engineering manager or engineering lead responsible for time spent on integration escalations. Willingness to install a local tool, supply logs, and pay is unvalidated. See [PRODUCT_POSITIONING.md](PRODUCT_POSITIONING.md) for competition, experiments, and pricing hypotheses.

## Jobs and user journeys

1. **Investigate an escalation.** Create a case, import JSON/JSONL logs and service-bound OpenAPI files, choose a transaction, inspect its observed graph, and open a finding's evidence. The result names a violated constraint without claiming an unproven root cause.
2. **Understand the integration.** Browse imported operations and their schemas. Read the expected behavior next to the observation. Optional workflow declarations describe business sequence; contracts alone do not establish that sequence.
3. **Hand off an actionable report.** Copy a concise deterministic summary and evidence identifiers from the workspace or MCP client. Formal report download is P1. A support analyst can explain why a missing field matters without losing the technical constraint.
4. **Verify a correction.** In the demonstration, the operator changes the synthetic service fixture, runs a bounded local test, and imports its new observations. Both runs remain visible. P0 proves this with a developer test harness; a user-facing request builder is P1.
5. **Handle an inconclusive case.** With missing bodies, identifiers, or contracts, the workspace exposes unknowns and suggests the next evidence to collect. It does not manufacture a complete trace.

## Requirements and measurable acceptance

All counts below are release targets, not achieved measurements. Scenario IDs refer to [DEMO_SCENARIOS.md](DEMO_SCENARIOS.md).

| ID | Tier | Requirement | Acceptance gate |
|---|---|---|---|
| R01 | P0 | Bounded evidence intake | Import a JSON array and JSONL file; preserve source locator and digest for every accepted event; report malformed records individually. Reject unsupported formats and limits before unsafe allocation. D07 passes. |
| R02 | P0 | Explicit contracts and operation catalog | Bind each OpenAPI JSON document to a service/environment/version; list method, route, schemas, required fields, and source pointer. Invalid documents cannot become active expectations. |
| R03 | P0 | Honest transaction correlation | D01–D06 and D08–D09 produce exactly the annotated memberships and supported edges; time proximity alone produces no confirmed causal edge. |
| R04 | P0 | Scoped contract validation | D01 detects the missing currency; D02 has zero contract violations; D03 distinguishes an invalid type from an observed error response. Missing/redacted data is never treated as a proven missing field. |
| R05 | P0 | Evidence-backed diagnosis | Every emitted finding satisfies the finding schema and references resolvable observation and expectation evidence; unsupported/insufficient checks are explicit. No fixture names or transaction IDs select conclusions. |
| R06 | P0 | Independent visual workspace | A user imports a bundle, selects a transaction, clicks an observed node and a finding, and reads the relevant source excerpt without a terminal or AI account. Empty, loading, partial, and error states are exercised in Playwright. |
| R07 | P0 | Minimal MCP interface | Three tools complete load → investigate → inspect evidence through an actual SDK stdio client; published input/output schemas validate; facts and evidence IDs match REST for the same revision. |
| R08 | P0 | Understand It foundation | One Technical explanation states observation, expectation, consequence, uncertainty, and next test using finding fields. A hypothesis cannot be rendered as a verified fact. |
| R09 | P0 | Reproducible demonstration | Three local service identities produce failing and corrected executions from the same controlled defect; raw artifacts, run metadata, and test results distinguish them. D01/D02 plus an ambiguity case can be demonstrated in five minutes. |
| R10 | P0 | Privacy and isolation | No outbound fetch on import, no repository execution, no real secrets in output, no cross-case evidence retrieval. D10 security matrix passes. |
| R11 | P0 | Bounded performance and persistence | On the documented demo laptop, import and analyze 5,000 events totaling at most 10 MiB within 10 seconds in each of three warm runs; select/render a transaction of at most 200 events within 2 seconds. Restart retains redacted evidence and findings. |
| R12 | P1 | Read-only FastAPI discovery | Literal FastAPI routes and supported models have file/line references; dynamic registrations produce unresolved notices, not fabricated routes; traversal tests pass. |
| R13 | P1 | Expected vs Actual graph | Workflow-derived expected nodes remain visually distinct from observed nodes, including for an unobserved step. Both link to their own evidence. |
| R14 | P1 | Explanation levels | Beginner, Technical, and Expert variants contain identical finding IDs, factual assertions, uncertainty, and verification status; wording alone changes. |
| R15 | P1 | Safe request generation | Explicit operation and environment yield a schema-checked example, secret placeholders, side-effect warning, and correctly quoted cURL export for one declared shell. No request is executed by generation. |
| R16 | P1 conditional | Integrated local execution | Only if all security gates in ARCHITECTURE pass: explicit one-request authorization, fixed local target, no redirects, bounded response, saved run evidence. Otherwise no Execute button or execution MCP tool. |
| R17 | P2 | Broader product | Observability connectors, XML/SOAP, OTel, monitoring, patch assistance, remote service, tenancy, and richer framework discovery require separate scoped specifications and release gates. |

## User experience rules

Use four primary areas on one case screen: operation list, transaction graph, finding list, and evidence/explanation inspector. Creating a case and importing files precedes this screen. Use text badges as well as colors for confirmed/inferred/unknown and verified/not tested. Provide a keyboard-accessible event list equivalent to graph selection. Excerpts are plain text; untrusted logs must not render as HTML.

P0 shows actual observations and textual expected-vs-actual findings. Side-by-side business-flow visualization is P1. Absence of findings is displayed as “No violations detected in supported checks,” accompanied by coverage and unknowns; it is not displayed as “System healthy.”

## Success and validation

Engineering success is all P0 gates passing with saved results on a fresh local setup. Measure exact fixture findings and edge precision/recall against manually annotated ground truth. Report per-scenario results, not an invented real-world accuracy percentage. Changed IDs, ordering, and service labels must not change the semantic result.

Commercial discovery after the hackathon: recruit five relevant support/integration users; ask them to bring a sanitized case; observe time to first useful finding and evidence comprehension. Proposed continuation gate: at least three complete a supported case without builder intervention, two return with another case, and two agree to a concrete paid pilot discussion. These are experiment thresholds, not demand claims.

## Non-goals and explicit exclusions

- Universal log ingestion, autonomous root-cause proof, or complete distributed tracing from sparse logs.
- Production request execution, automatic patches, repository mutation, deployments, or credential discovery.
- Hosting, accounts, team collaboration, billing, RBAC, and live observability connectors during the event.
- A custom model-serving pipeline or mandatory LLM API integration. P0 AI assistance is supplied by the connected MCP client; web explanations use deterministic templates.
- Shipping/Fulfillment as a fourth service unless the three-service demo and all P0 gates already pass. Hotel XML workflows are post-MVP domain validation.

## Source-of-truth and open assumptions

Requirements originate in the user's T00 brief. [MVP_SCOPE.md](MVP_SCOPE.md) owns priorities; [INVESTIGATION_ENGINE.md](INVESTIGATION_ENGINE.md) owns data/semantic contracts; [ARCHITECTURE.md](ARCHITECTURE.md) owns runtime/security decisions. Source documents can disagree; the engine must preserve that disagreement. No inferred behavior outranks a selected contract or an explicit workflow rule silently.

The stated event window is November 20, 09:00 through November 22, 23:59 in Costa Rica. Exact eligibility and submission rules are user-provided constraints pending organizer confirmation. The public [Dojo homepage](https://www.trydojo.io/) advertises November 20–22, but does not establish all the detailed rules in the brief. No Marketplace acceptance or submission has been obtained.
