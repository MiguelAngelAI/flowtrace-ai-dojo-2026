# T03 verification record

Status: **completed / PASS for canonical T03**, not full MVP/release acceptance. Phase: event. Initial verified implementation snapshot: `2026-11-20T18:53:02.628522-06:00`; final code verification record: `2026-11-20T19:08:55.287466-06:00`, America/Costa_Rica. No timestamp was backdated. The Day 1 LATE_CAPTURE and previously disclosed Windows clock-service limitation remain unchanged.

Starting HEAD was exactly `19d844f36d47a9357f54df21bfaca48300fefc60`, on clean `codex/event-20261120` in the existing competitive worktree. Main remained `8fd506fccaa617f0dd47f9db4d455c5e695f044d`. The 195-test T02 gate passed before editing. No private pre-event code, original repository files, history or backup was accessed/imported/copied/merged/cherry-picked. AI assistance was used for implementation, review and running actual assertions.

See [implemented semantics and interface](T03_TRANSACTIONS.md) and [machine-readable verification](evidence/T03_VERIFICATION.json).

## Executed acceptance matrix

| Gate | Actual assertions |
|---|---|
| D01 | Four observed nodes, exactly two request/response links and one explicit Orders-to-Payments parent link; one missing-currency constraint with original pointers; failed payment makes conditional Inventory not applicable; no invented Inventory node or missing-step violation |
| D02 | Six observed nodes, three request/response links and two parent links; zero contract violations; all workflow steps observed. These are synthetic saved observations, not a T06 executed service correction |
| D03 | Separate string-type/minimum violations at amount; no coercion or scenario-name diagnosis |
| D04 | Uncovered 500 is an unexpected-response violation; declared 422 is an observed failure without a response-contract violation |
| D05 | Missing body/no contract/no identifiers remain unknown; explicit empty/null bodies remain invalid; unpaired requests remain visible without fabricated responses |
| D06 | Zero/one/two candidate controls: only a unique configured business/operation/time candidate yields an inferred edge; ambiguous alternatives never produce a confirmed edge; timestamp-only control produces none |
| D08 | Separate retry pairs under skew; exact duplicate identified observations retain both references but do not add a call/node; mixed retry responses leave conditional expectations unknown |
| D09 | Same traces in different environments remain isolated; reused roots/business IDs and disagreeing parent identifiers remain unresolved; impossible span reuse, cycles and trace-less bridges between conflicting traces cannot create confirmed dependencies |
| Selection/catalog | Trace, service-scoped request, individual event and configured business selectors; explicit-link recovery without trace; example exclusion, unknown-environment source partition, timezone bounds and >200-event rejection |
| Contracts | Ambiguous templates, unresolved competing contracts and unsupported schemas remain unknown; explicit contract selection affects only the new revision |
| Workflow | Known false/missing/successful prerequisites yield not-applicable/unknown/expected-but-not-observed respectively; observed successor with false prerequisite is conflict; multiple workflows require selection; separate missing steps retain distinct expectation IDs |
| Provenance | Every graph node/edge and finding reference resolves through same-case/revision persisted evidence; contract findings cite both observation and expectation; contradictory nonmember witnesses remain separately referenced; other cases/revisions cannot leak |
| Determinism | Exact graph equality after twelve input permutations; repeated application result equality; renamed service/trace/request/span IDs retain equivalent computed edge semantics; historical revision result remains unchanged after later imports |
| Output safety | Generated Mermaid identifiers, hostile-label codepoint escaping, no HTML/directive/newline insertion, structural graph/Mermaid correspondence; canonical result JSON Schema validation; verification always not_tested |
| Regression | All 195 previous tests continue to pass, including SQLite restart/rollback/redaction and actual official SDK stdio compatibility |

Additional identity-basis controls exercise request-only, trace/span-only, no identifiers and wrong-service pairing. Missing timestamps do not block explicit links. Redacted/different business keys, absent/out-of-window timestamps and conflicting traces prevent inferred associations. Engine modules do not read oracle files or branch on fixture/service names.

## Actual computed correlation metrics

The test harness compares computed confirmed edges to explicit ground-truth sets. These metrics cover only D01/D02; they do not estimate production accuracy, heuristic-candidate accuracy or every possible trace topology.

| Fixture | True positives | False positives | False negatives | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| D01 | 3 | 0 | 0 | 1.0 | 1.0 |
| D02 | 5 | 0 | 0 | 1.0 | 1.0 |
| Combined | 8 | 0 | 0 | 1.0 | 1.0 |

Confirmed edges include five request/response pairs and three explicit parent links across those two fixtures. Inferred associations are tested separately and never counted as confirmed causal predictions. Metrics were computed during actual test runs and saved under ignored `artifacts/t03/`, then included in the sanitized JSON record.

## Commands and results

All commands ran in the competitive worktree. Local logs/JUnit XML/wheels are ignored under `artifacts/t03/`; they are not public evidence links. The JSON report preserves exact JUnit timings, which differ slightly from console wall time.

| Command | Result |
|---|---|
| `.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t03/t02-gate.xml` | Exit 0; 195 passed before edits |
| `.venv/Scripts/python.exe -m pytest tests/test_transactions.py -q --junitxml=artifacts/t03/first.xml` | Exit 0; first 36 T03 tests passed |
| `.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t03/review.xml` | Exit 0; 248 passed |
| `.venv/Scripts/python.exe -m pytest tests/test_transactions.py -q --junitxml=artifacts/t03/witness-review.xml` | Exit 0; 53 T03 tests passed |
| `.venv/Scripts/python.exe -m pip wheel --no-deps --no-build-isolation --wheel-dir artifacts/t03/wheels .` | Exit 0; final project wheel built after review changes |
| `.venv/Scripts/python.exe -m venv .venv-t03-verify` | Exit 0; new isolated environment created without replacing an existing environment |
| `.venv-t03-verify/Scripts/python.exe -m pip install --no-index --find-links artifacts/t02/wheels --require-hashes -r requirements-win-py312.lock` | Exit 0; unchanged 48-package dependency lock installed offline with hash verification |
| `.venv-t03-verify/Scripts/python.exe -m pip install --no-index --no-deps --force-reinstall artifacts/t03/wheels/flowtrace_ai-0.1.0-py3-none-any.whl` | Exit 0; final non-editable project wheel installed |
| `.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t03/release.xml` | Exit 0; **253 passed**, zero failed/errors/skipped; 32.20 s console |
| `.venv-t03-verify/Scripts/python.exe -m pytest -q --junitxml=artifacts/t03/fresh-release.xml` | Exit 0; **253 passed**, zero failed/errors/skipped; 32.43 s console |
| `.venv/Scripts/python.exe -m pip check` and `.venv-t03-verify/Scripts/python.exe -m pip check` | Both exit 0; no broken requirements |
| `.venv/Scripts/python.exe scripts/mcp_smoke.py` | Exit 0; real official MCP 2.3.0 stdio subprocess, protocol 2026-07-28, discovery/schema/typed call/invalid-input rejection passed |

There are **253 unique tests: 195 prior tests plus 58 T03 tests**. Repeated environment runs do not multiply the unique count. Intermediate 249/253-test passes are also retained in the JSON record. No failed test execution occurred in this task. Review still tightened reused-span/trace-bridge rules, nonmember witness visibility, relationship-specific suppression, distinct workflow-step provenance and unmatched-request reporting, then reran the changed final code.

Dependencies are unchanged: Python 3.12.6; Pydantic 2.14.4; FastAPI 0.165.0; official MCP 2.3.0; Pytest 9.2.0. No frontend or unrelated package was installed. The SDK smoke remains compatibility-only and does not implement or claim product MCP tools.

## Limitations and handoff

Results rely on bounded imported evidence and explicit configuration. Body validation retains T01's support profile; missing versions and unsupported parameter/schema semantics remain unknown. One configured string business-key pointer is supported; no automatic attribute/correlation alias mapping. Retry/workflow uncertainty is conservative; no latest-attempt or clock-skew repair. Duplicate coalescing requires exact identified observations. Analyses are recomputed read-only rather than stored in a cache; immutable input revisions provide repeatability. The catalog returns bounded application data without an HTTP pagination API. Contradictory witnesses may be referenced outside the selected member nodes, always within the same case/revision.

NOT RUN: performance benchmark, browser-rendered Mermaid/UI journey, product MCP investigation sequence, desktop client, T06 three-service execution, full release/submission gates, push, merge, deployment or publication. The D02 fixture is not represented as an executed integration fix. Visual rendering and transport exposure belong to later tasks.

T03 acceptance passes within its canonical scope. T04 can consume `TransactionService` and the canonical result schemas after a separate user instruction. No T04 work was started. The normal local commit containing this record is reported after commit; no existing history is rewritten.
