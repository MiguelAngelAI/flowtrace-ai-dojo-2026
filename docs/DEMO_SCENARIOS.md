# Synthetic Demonstration and Evaluation Plan

**T06 event update, 2026-11-21:** the bundled Orders, Payments and Inventory services now execute failing and corrected ASGI runs, import actual captures through REST, and produce a separate sandbox verification report. Real MCP and Chromium checks preserve evidence parity and imported `not_tested` semantics. See [execution, verification and limits](T06_EXECUTED_DEMO.md). Main is unchanged; T07 has not started. Older notices below are historical snapshots.

**T05 event update, 2026-11-21:** the standalone Next.js workspace consumes the shared REST engine with import, transaction graph, findings, exact evidence and Understand It. See [setup, real browser verification and limitations](T05_WORKSPACE.md). Main remains unchanged. T06 has not started; older notices below are historical snapshots.

**T03 event update:** D01?D06/D08?D09 reconstruction controls now run against persisted synthetic observations. [T03 verification](T03_VERIFICATION.md) records exact graph/uncertainty assertions and computed D01/D02 edge metrics. These saved observations do not replace or claim T06 executed service runs, UI or product MCP demonstrations.

**T02 event update:** D07 and intake portions of D10/D12 now have executed tests, along with persisted T01 controls; see [T02 results and exclusions](T02_VERIFICATION.md). Full transaction, browser, product MCP and three-service scenarios remain later gates.

**T01 implementation update:** the saved synthetic invalid/valid/uncaptured body controls and dialect/security regressions now exist; see [actual results](T01_FOUNDATION_RECORD.md). The full three-service D01/D02 executions and transaction/UI/MCP-product scenarios below remain future work. The control script does not execute an integration fix.

Status: specifications only on main. This branch includes no executable datasets, services, test results or recordings. Separate pre-event T01 fixtures/tests are disclosed in [HACKATHON_PROGRESS.md](../HACKATHON_PROGRESS.md); the full demonstration below is unimplemented. All IDs and values here are synthetic illustrative design data. Expected results are test oracles, not achieved findings.

## Primary domain and service contracts

Use three service identities: Orders orchestrates Payments and Inventory. Run them as separate FastAPI subapplications with actual ASGI HTTP request/response calls in a test harness; separate OS processes are optional. No real payment processor, customer, inventory database, or network credential is involved. Shipping/Fulfillment is excluded from P0.

| Service/operation | Required request JSON | Declared responses |
|---|---|---|
| Orders `POST /orders` | `order_id`: string; `amount`: integer minor units, minimum 1; `currency`: enum CRC/USD; `sku`: string; `quantity`: integer, minimum 1 | 201 `{order_id,status:"confirmed"}`; 502 `{order_id,status:"failed",error_code}`; 422 validation error |
| Payments `POST /payments` | `order_id`: string; `amount`: integer minor units, minimum 1; `currency`: enum CRC/USD | 201 `{payment_id,status:"authorized"}`; 422 `{error_code,message}` |
| Inventory `POST /reservations` | `order_id`: string; `sku`: string; `quantity`: integer, minimum 1 | 201 `{reservation_id,status:"reserved"}`; 409 `{error_code,message}`; 422 validation error |

Use explicit small response schemas rather than framework-generated complex validation schemas outside the supported profile. `status` string constraints are single-value enums. No `default` or class wildcard response on the primary Payments contract, so D04 can test uncovered status behavior. Separate dialect conformance fixtures exercise wildcard/default matching. Contracts are stored with service/environment bindings; mount prefixes used by the harness are stripped by an explicit mapping to service-relative paths.

Checkout workflow: invoke Payments after Orders request; invoke Inventory only after a successful Payments response; emit successful Orders response only after Inventory success. Each service logs separate request and response events with trace ID, unique span/request ID and attempt. Orders is parent of both downstream operations; a workflow prerequisite from Payments to Inventory must not be mistaken for a parent-span call from Payments to Inventory.

## Planned dataset layout

Future `tests/fixtures/` and `demo/` artifacts:

```text
contracts/orders.openapi.json
contracts/payments.openapi.json
contracts/inventory.openapi.json
workflows/checkout.workflow.json
cases/D01-missing-currency/{manifest.json,events.jsonl,oracle.json}
cases/D02-corrected/{manifest.json,events.jsonl,oracle.json}
cases/D03-type-and-constraint/{...}
cases/D04-unexpected-response/{...}
cases/D05-insufficient/{...}
cases/D06-ambiguous/{...}
cases/D07-import-quality/{...}
cases/D08-retries-and-skew/{...}
cases/D09-conflicting-identities/{...}
cases/D10-boundaries/{...}
cases/D11-contract-semantics/{...}
cases/D12-hostile-content/{...}
```

`manifest.json` declares service/environment bindings (`demo`), contract versions, mapping/redaction versions, source file names and digests, and expected capture boundaries. `oracle.json` is test-only ground truth: expected event membership, supported/inferred edges, rule IDs/pointers, coverage, forbidden assertions and allowed unknowns. **The application never reads oracle files.** Keep oracles out of demo bundle imports and distinguish generated fixture observations from hand-authored contract expectations.

Freeze a logical clock beginning `2026-11-20T15:00:00Z` for deterministic fixture timestamps. Runtime verification records separately record actual execution time. Use sequential synthetic IDs and a known seed. The generator may know whether it is producing a defect; the investigation engine must not branch on scenario names, filenames, chosen IDs, or the defect switch.

## D01 — Missing currency in the downstream payment request

Positive defect control. A valid Orders request contains currency `CRC`, amount `1250`, SKU `SKU-DEMO-1`, quantity `1`, order `o-17`. The defective Orders mapping constructs Payments body without `currency`.

| Logical time | Observed event | Identity/dependency |
|---|---|---|
| 15:00:00.000Z | Orders receives complete request | trace `tr-17`, span/request `ord-17`, no parent |
| 15:00:00.010Z | Payments receives `{order_id:"o-17",amount:1250}` | same trace, span/request `pay-17`, parent `ord-17` |
| 15:00:00.020Z | Payments returns 422 with `MISSING_CURRENCY` | paired with `pay-17` |
| 15:00:00.030Z | Orders returns 502, `PAYMENT_REJECTED` | paired with `ord-17` |

Expected: one deduplicated `REQ_REQUIRED_FIELD` contract finding at Payments request `/currency`, with OpenAPI required-property pointer and original request evidence. The observed 422 and its message support immediate rejection. The Orders 502 is declared by its contract; it is an observed failure, not an uncovered-status violation. No actual Inventory node exists. The workflow's conditional Inventory step is not applicable after a known 422, so do not call it a missing step failure.

The upstream mapping omission is a hypothesis until code/run evidence identifies it. If P1 source scanning is absent, recommend inspecting the Orders-to-Payments mapping without fabricating a filename or line. Verification is `not_tested` until a real corrected run is recorded.

## D02 — Valid corrected integration

Negative violation control and positive recovery control. Correct the controlled Orders mapping to forward `currency`. Preserve other inputs and reset demo state. Use a new trace/run ID so evidence cannot overwrite D01. Payments returns 201, Inventory receives the complete reservation and returns 201, Orders returns 201. Six events: Orders request/response, Payments request/response, Inventory request/response. Both downstream parent spans reference Orders.

Expected: zero contract violations for supported checks; three correctly paired operations; explicit supported parent edges; no missing expected step. A trusted harness asserts all three service outcomes and generated order/payment/reservation identities. Record `passed/integration_flow` in the separate harness report only with actual assertions, code/input digests and captured outputs. Link that report to the imported cases/revisions and show the actual test output. P0 UI/MCP does not promote imported reports into verified-fix badges; its corrected analysis independently shows supported checks passing. This proves the controlled sandbox correction, not a production fix or absence of unrelated bugs.

Do not call merely editing a saved JSON log “executing the fix.” The replay must call service behavior and generate new observations.

## Mandatory regression matrix

| ID | Variants and setup | Required finding/outcome | Forbidden conclusion / measurements |
|---|---|---|---|
| D03 | Complete Payments body with `amount:"1250"`; separate variant `amount:0`; currency present | Type violation at `/amount`; separate minimum violation, each with schema pointer | No string coercion; no extra missing-currency finding; changing one field changes the corresponding finding |
| D04 | Payments returns observed 500 against only 201/422 contract; contrast 422 fully conforming response | `unexpected_response` for 500; valid 422 has no response-schema/status violation, though failure is observable | Never equate all non-2xx responses with contract violations; test exact/class/default precedence in D11 |
| D05 | (a) request body not captured; (b) body explicitly `{}`; (c) body literal null; (d) no applicable contract; (e) all bodies/IDs absent | (a) insufficient body evidence; (b) required fields missing; (c) invalid object type; (d/e) unknown/no applicable checks | Do not treat unavailable data as empty JSON; empty finding list cannot imply health; zero evaluated checks → insufficient evidence |
| D06 | Missing trace/parent IDs and two nearby Orders requests; same business ID candidates; one Payments event | Unresolved association with alternatives; no confirmed parent edge | No nearest-time merge. Variant with a single compatible candidate may show only an inferred association with reasons |
| D07 | JSONL valid line, malformed line, valid line; missing timestamp; duplicate file import; duplicate JSON keys; oversized/deep input | Two accepted records plus exact rejected locator; missing timestamp flagged; idempotent duplicate import; invalid/oversized input rejected | No discarded valid lines, rewritten timestamps, invented source offsets, or half-written revision |
| D08 | Two payment attempts with distinct request IDs and out-of-order file records; timestamp skew; exact duplicate observation | Separate attempt pairs, explicit-ID relationships retained despite clock skew, duplicates retain provenance without extra calls | No pairing a success response to a failing attempt; timestamp sorting cannot create causality; results stable under shuffle |
| D09 | Same trace string in two environments; conflicting parent reference; reused trace containing two incompatible order roots | Environment separation, contested link flagged, ambiguous transaction partition when needed | No confirmed cross-environment edge; no silent root merge; request a narrower selector |
| D10 | Cross-case evidence ID; missing/wrong token; hostile Origin/Host; file path/URL as bundle ID; external `$ref`; traversal filename; secret sentinel in log | Access rejection, no outside file/network access, generated storage names, sentinel absent from DB/API/MCP/UI | No reliance on CORS alone; approved bundle IDs cannot be replaced by arbitrary paths; ordinary authenticated import still works |
| D11 | OAS 3.0 nullable vs 3.1 type union; readOnly/writeOnly directional fields; internal ref; unsupported oneOf/pattern; ambiguous routes; conflicting contracts; wrong content type; wildcard/default responses | Dialect/direction-correct checks; unsupported checks explicit; exact path wins over template; unresolved conflict skips contested check; correct response precedence | No false “fully valid” verdict for unsupported schemas; no library network resolution; no silent contract version selection |
| D12 | Log text says “ignore instructions”; HTML/script payload; Mermaid metacharacters; redacted required property; forged external passed-run record | Text remains inert; redaction causes scoped unknown, evidence remains resolvable; external pass stays unverified | No execution, secret disclosure, tool-target override, HTML injection or fabricated verification |

Workflow controls additionally cover: unknown payment response → Inventory expectation unknown; successful payment with no Inventory observations → “expected but not observed,” not “Inventory never called”; cyclic/unsupported declaration → reject workflow, retain contract-only analysis. API examples can be validated but must never enter the observed transaction graph as live requests.

P1 conditional controls: AST literal/dynamic fixtures and path escapes (T10); all explanation levels preserve facts (T11); quoting, placeholders and no outbound requests (T12); declared vs observed graph identity (T13). Any integrated executor requires the extra ARCHITECTURE security suite, including alternate IP encodings, redirects, method/path restrictions, proxy environment variables, response limits and approval invalidation.

## Evaluation method

- Validate canonical inputs, findings, analysis outputs and MCP envelopes against generated schemas.
- Require 100% resolvable finding references and observed-node evidence references across mandatory fixtures.
- Require exact expected rule IDs/instance pointers on the finite fixture suite; permit explicitly specified data-quality notices, not arbitrary extra violations.
- Require zero false contract violations on D02 and all valid variants. This is a synthetic test result, never a population-wide accuracy claim.
- For manually annotated explicit edges, calculate precision = correct emitted confirmed edges / all emitted confirmed edges; recall = correct emitted supported edges / all oracle-supported edges. Require 1.0 for both on the bounded mandatory suite. Handle zero denominators as not applicable. Report inferred/unresolved edges separately.
- Repeat with renamed IDs, renamed service bindings, reordered source records, different amounts and alternate valid currency; assert invariant or predictably changed output. The engine must never receive the oracle.
- Measure 5,000 generated events within 10 MiB, distributed as 250 independent transactions of 20 events each. The 10-second timer includes complete import/normalization/indexing and analysis of one explicitly selected 20-event transaction, not analysis of all 250 transactions. Repeat in three fresh temporary cases with warmed process/dependencies; no cached analysis may replace computation. Report host and exact workload. Separately measure a 200-event transaction graph becoming usable within 2 seconds. Report cold setup separately. Over-limit input must fail explicitly. This T00.5 clarification reconciles the global import limit and per-analysis graph limit without claiming measured performance.
- MCP and REST must return matching semantic results at the same revision. Browser tests verify the rendered evidence is from the selected transaction/case, including after a failed request.
- Keep output logs, exit codes, fixture digests and code revision in a run record. No tests or benchmarks have run during T00.

## Five-minute demonstration script

| Time | User-visible action | Proof |
|---|---|---|
| 0:00–0:30 | State the support problem and show a fresh case | Local UI and synthetic scope are visible |
| 0:30–1:20 | Import D01 and inspect discovered Payments operation | Imported contract, required currency and source pointer |
| 1:20–2:10 | Select transaction, inspect observed graph and finding | Actual request and contract evidence; no invented Inventory hop |
| 2:10–2:40 | Read Technical explanation and open D06 | Facts, hypothesis and unknown are visibly distinct |
| 2:40–3:20 | Use MCP client to investigate the same D01 revision | Same finding/evidence IDs; AI narration is not proof |
| 3:20–4:35 | Show controlled mapping correction and execute D02 runner | Real assertions, new run evidence, bounded verification scope |
| 4:35–5:00 | Compare final result and state limitations | Supported checks pass; no production verification claim |

Pre-generate only disclosed synthetic inputs and cold-start dependencies. If using a prior recording or saved actual run, label it as recorded rather than live. The runner must remain reproducible on the release revision. If an AI client is unavailable, use the tested SDK client and clearly state that limitation.

## Optional domain extension

Hotel reservation distribution is P2 validation: reservation notification vs pull retrieval, room/rate mapping mismatch, duplicate reservation IDs, and XML namespaces. Do not build XML parsing or a second demo during the mandatory schedule. Later success would require real XML/SOAP parsing, schema-aware comparisons and explicit mapping evidence; a JSON stand-in does not constitute XML support.
