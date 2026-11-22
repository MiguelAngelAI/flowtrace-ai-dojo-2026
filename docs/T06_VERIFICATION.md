# T06 verification record

Status: **completed / PASS for T06**, on `codex/event-20261120`. Initial clean HEAD
was `c8163458fa1f784cc7fcf375954a863525bf7eae`; main remains
`8fd506fccaa617f0dd47f9db4d455c5e695f044d`. Before implementation, the accepted
277-test suite passed in 47.50 seconds. All work used the existing competitive
worktree. No private pre-event source, repository, history or backup was accessed.

Final CLI execution: **2026-11-21T18:28:44.111014-06:00 through
2026-11-21T18:28:44.683444-06:00**, America/Costa_Rica. Record prepared at
2026-11-21T18:35:25.974437-06:00. The synthetic event clock is separately declared
and is not a backdated execution timestamp.

## Executed outcomes and provenance

The pair passed 11 pair-level assertions. D01 passed 15 assertions about its
expected failing execution and 19 investigation assertions. Its actual integration
outcome is **failed**, not a verified fix. D02 passed 18 service assertions and
17 investigation assertions; its separate local verification is
**passed / integration_flow**. Every recorded assertion is computed from execution,
state, HTTP responses or returned REST data.

| Run | Case / revision | Actual result |
|---|---|---|
| D01 | `7c485ff79b26463c8d04f9122374939f` / 1 | Full Orders input; Payments payload omits currency; Payments 422 `MISSING_CURRENCY`; Orders 502 `PAYMENT_REJECTED`; Inventory not invoked; four events, three links |
| D02 | `9ff361899b3b4b16923dc23180e9dc18` / 1 | Same input after reset, currency forwarded; Payments 201 authorized; Inventory 201 reserved; Orders 201 confirmed; six events, five links |

D01 finding `cee4c9f34df5fd74e9584e7b363c3a06` is `REQ_REQUIRED_FIELD` at
`/currency`. Its exact evidence references are:

| Evidence role | ID | Source locator |
|---|---|---|
| Payments request body | `111e9e88e86c7577e7503d9e9fef7795` | `/lines/1/http/request/body/value` |
| Payments source record | `556ee54fa0e4e50cbc07b8bc921cf59a` | `/lines/1` |
| Required contract field | `06f2e3928b2726e2be7603ef8a05e82d` | `/components/schemas/Input/required/2` |

The contract excerpt is `"currency"`; the captured Payments body is
`{"amount":1250,"order_id":"o-17"}`. All references resolve in the same case and
revision with source/excerpt hashes. Original upload hashes and sanitized source
hashes are distinguished. Every graph node's source excerpt equals an actual
captured record. Exact edge assertions verify Orders-to-Payments and, only in D02,
Orders-to-Inventory parent calls, plus request/response pairs. No inferred or
invented causal edge appears. D01 `reserve` is not applicable; no independent
Inventory failure/missing-step finding exists. D02 has zero findings and all three
workflow steps observed. Imported analysis always retains its existing
`not_tested / schema_only` verification semantics.

The full local report is
`artifacts/t06/t06-acceptance-20261121/evidence/run-report.json`. The reviewed
[execution extract](evidence/T06_EXECUTION.json) preserves real request/response
captures, assertions, state, findings, graphs, source/evidence references and
digests; its original-report hash identifies the complete local artifact. It is
explicitly an extract, not an additional execution. Setup and report interpretation
are in [T06_EXECUTED_DEMO.md](T06_EXECUTED_DEMO.md).

## Actual commands and results

Commands ran from the competitive root unless stated otherwise. The
[machine-readable verification manifest](evidence/T06_VERIFICATION.json) records
start timestamps, wall durations, exit codes, source/log/report hashes and versions.
All final commands below exited **0**, with no final failures or skips.

| Command | Observed result |
|---|---|
| `.venv/Scripts/python.exe -m pytest -q` | **292 passed in 49.75s**, including all 277 prior tests and 15 T06 additions |
| `.venv/Scripts/python.exe -m pip check` | No broken requirements |
| `npm.cmd --prefix web run schemas:check` | Canonical Pydantic/TypeScript schemas agree |
| `npm.cmd --prefix web run typecheck` | Passed |
| `npm.cmd --prefix web run test:unit` | **8 passed** |
| `npm.cmd --prefix web run build` | Production Next build passed |
| `npm.cmd --prefix web run test:e2e` with `FLOWTRACE_E2E_RUN=t06-regression` | **22 passed in 49.4s**; saved-observation T05 regressions remain explicitly separate from T06 executions |
| `npm.cmd --prefix web run test:e2e -- --config=playwright.t06.config.ts` | **2 passed in 10.3s**, real freshly executed D01/D02 cases |
| `.venv/Scripts/python.exe -m flowtrace.demo.run --run-id t06-acceptance-20261121` | Actual pair execution/import and all assertions passed; retained database/report |
| `.venv/Scripts/python.exe -m pip wheel --no-deps --no-build-isolation . --wheel-dir artifacts/t06-validation/wheels` | Built wheel; archive contains all five demo modules and exact direct httpx2 pin |

Focused development runs also executed `pytest tests/test_demo.py -q --tb=short`
(14 passed) and `pytest tests/test_demo_interfaces.py -q --tb=short` (1 passed).
They are repetitions of tests in the 292-test suite, not additional unique tests.

The official **MCP 2.3.0** client spawned the real stdio adapter and discovered
exactly the three existing tools. It called all three for both freshly executed
cases; case data, analysis, findings, graph and full evidence matched REST.
Protocol: **2026-07-28**. D01 resolved 21 evidence references and D02 resolved 28.
The SDK test's case IDs differ from the retained CLI and browser cases because
each test executes a new pair with a new disposable database. The manifest records
these identities and links the SDK result to its original execution-report hash.

Tests deny all socket connects during deterministic execution/import, plus DNS,
connect-ex and datagram sends. On Windows, the event loop's private wakeup socket
is created before the per-test guards; the services execute afterward under the
guards. Actual MCP and browser integration use only the fixed loopback backend.
Malicious external/local service URLs and unexpected paths are rejected by the
ASGI transport without an outgoing connection. UI browser requests are restricted
to `127.0.0.1`. No confidential source data or external credentials are used.

The report/REST tests reject an unsupported verification-report kind, reject a
disguised verification field in event mapping, preserve old revisions, verify
cross-case evidence rejection, and confirm that there is no execution endpoint.
A controlled failed state assertion produces exit 1 and a failed saved report.
Identical runs reproduce captures after deliberately dirtying sandbox state;
renamed runs retain equivalent responses. Reopening the persisted database with
a fresh application instance reproduces the exact analysis. Existing T02/T04
rollback, authentication, isolation and MCP failure controls also pass.

## Real screenshots and browser reports

Five genuine Playwright Chromium PNGs were captured and visually inspected;
their SHA-256 hashes appear in the verification manifest:

- [D01 executed investigation](../output/playwright/t06/screenshots/d01-executed-investigation.png)
- [D01 request evidence](../output/playwright/t06/screenshots/d01-executed-request-evidence.png)
- [D01 exact contract expectation](../output/playwright/t06/screenshots/d01-executed-contract-evidence.png)
- [D02 executed investigation](../output/playwright/t06/screenshots/d02-executed-investigation.png)
- [D02 exact Inventory evidence](../output/playwright/t06/screenshots/d02-executed-inventory-evidence.png)

The T06 HTML report is `output/playwright/t06/report/index.html`; its JSON report
is `artifacts/t06-browser/playwright.json`. T05 regression artifacts use separate
`t06-regression` directories. Earlier T05 screenshots/reports were preserved.
These images and raw reports remain ignored local artifacts; the committed
manifest preserves their identities. Browser **159.0.8154.6**, Playwright **1.65.1**.
Tests verify exact API parity, source IDs/excerpts, graph counts, conditional workflow,
and keyboard Inventory selection; no successful API response is mocked.

## Review, dependencies and failed attempts

An independent read-only review found no critical or important issue. Two minor
items were fixed before final validation: actual Content-Type capture instead of
a synthesized media type, and complete evidence ID/excerpt assertions in browser
tests. A further provenance assertion checks each graph source against the actual
capture and checks the exact relation set. No engine/UI application correction
was required. The staged diff and scoped secret/path audit are recorded in the
verification manifest; reviewed generated content is intentionally synthetic.

Dependency change: promote already locked **httpx2 2.16.2** to a direct runtime
dependency. The Windows hash lock and every package version remain unchanged.
Python **3.12.6**, FastAPI **0.165.0**, Pydantic **2.14.4**, Uvicorn **0.54.0**,
AnyIO **4.16.0**, Pytest **9.2.0**, Node **22.20.0**, npm **10.9.3**. Frontend pins
are unchanged. The wheel check does not claim a fresh-environment install gate.

Failed development attempts, retained rather than counted as acceptance:

1. Initial test collection used the uninstalled `httpx` module name; inspection
   found the existing pinned `httpx2` API. No second client library was installed.
2. Six initial tests failed, with six teardown errors, because the Windows event
   loop constructed its own wakeup socket after the strict network guard. The
   loop is now initialized before the guards, which still cover all demo calls.
3. Two REST tests initially expected a nonexistent `ok` envelope flag. The harness
   now follows the canonical `error`/`data` DTO; the API was not changed.
4. An initial npm-exec invocation resolved the Playwright config from the wrong
   working directory and did not launch a browser. The package script is used.
5. First browser execution: one passed, one failed because the test selected an
   item inside a collapsed event list. It now expands the list with the keyboard.
6. Strengthening browser assertions exposed a TypeScript optional-array error.
   An explicit nonempty evidence guard corrected it; type-check/build and both
   browser suites then passed. No failed run is represented as successful.

7. Visual review found an evidence screenshot during graph resize. Capture now
   invokes the existing Fit View control and asserts readable scale. A first
   follow-up used the wrong capitalization in a test locator (two failed); the
   existing control selector corrected it. Type-check and both T06 journeys
   passed again, with five fresh screenshots. Application code is unchanged.

Limits: synthetic sandbox and one controlled mapping only; no production-fix
claim, remote services, general request execution, report signature or desktop
MCP certification. The engine's known schema/uncertainty limits remain. T07 full
release/performance/clean-install gates are **NOT RUN**. T06 acceptance passes and
T07 dependencies are ready, but T07 has not started. No push, merge, deployment,
publication or submission occurred. The actual LATE_CAPTURE baseline and disclosed
November 16 private prototype remain unchanged.
