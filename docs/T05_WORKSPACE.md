# T05 standalone investigation workspace

**UI refinement:** a subsequent user-authorized product/interaction pass is recorded in [T05_UI_REFINEMENT.md](T05_UI_REFINEMENT.md). The original 14-test acceptance and artifact hashes below remain a dated snapshot.

T05 is implemented on `codex/event-20261120`, from accepted T04 `cdd71b5c37e836c1b9dda0d621479675974a4221`. Main remains the documentation baseline. See the [canonical task](prompts/T05_VISUAL_WORKSPACE.md), [design](../web/DESIGN.md) and [run manifest](evidence/T05_VERIFICATION.json).

## Local setup and journey

Use the existing Python 3.12 environment and [T02 backend setup](T02_INTAKE.md#run-locally). Enter the same private backend token in the workspace; it stays only in page memory. The backend binds `127.0.0.1:8000` and retains its existing ignored sanitized SQLite database. In another terminal at the competitive worktree root:

```powershell
npm --prefix web ci
npm --prefix web run schemas:check
npm --prefix web run typecheck
npm --prefix web run build
npm --prefix web start
```

Open `http://127.0.0.1:3000`. No external AI account or MCP client is needed. Reload or Clear session removes the token and session case list; cases remain in SQLite. Reopen by ID and optional revision. Record the case ID if needed later. This session's case selector is not a global case search.

Create a case, choose JSON/JSONL observations and JSON OpenAPI contracts, specify file kind/service/environment/API version, then import. The [flowtrace-v1 mapping and limits](T02_INTAKE.md) still apply; YAML and arbitrary logs remain unsupported. Optional workflow JSON and explicit contract selection use the existing API. Partial JSONL retains valid rows and rejection diagnostics. Changed selections create immutable revisions. Catalogs load bounded pages.

Select a transaction, inspect the graph or keyboard event list, select a finding and inspect its observation and expectation. Understand It renders the engine's Technical explanation, assertion descriptions, exact instance/schema pointers, uncertainty and next-evidence guidance. It invents no root cause or recommendation. The inspector displays source kinds, exact excerpts, document/line locators and digests. Technical detail expands on request. Graph position never claims causality. No violations in supported checks does not mean system health or a verified fix.

After a lost connection during a write, refresh before retrying. Confirmed writes whose subsequent read fails retain a recovery action and the saved ID/revision. Stale revisions and selection changes clear old analyses and evidence.

## Architecture and security

`web/lib/generated.ts` and `schema.json` come from live Pydantic DTOs via `scripts/export_web_schemas.py`; `schemas:check` fails on drift. AJV validates canonical analysis/transaction/evidence references and consumed transport projections. Case/revision/selector identity checks and cancellation with generation guards prevent adoption of late or mismatched data. Lossless numeric parsing preserves evidence integers beyond JavaScript's safe range. Empty JSON Pointer is labeled document root, distinct from `/`.

React Flow displays only engine nodes and edges. No frontend diagnosis, correlation, database, target execution, LLM or product MCP implementation was added. React text rendering escapes labels/excerpts. Tokens are absent from browser storage, cookies, URLs and screenshots. Requests use a fixed loopback API, omit cookies, reject redirects and disable caching. Each excerpt's observed/expected role derives from its actual source kind, including mixed reference sets.

The only backend correction makes sanitized rejection responses readable by already allowlisted browser Origins/Hosts. Authentication still rejects with 403 and no case data. Hostile or duplicate Origin/Host receives no CORS permission. Five new tests cover this boundary. Engine, persistence and Python lock are unchanged.

## Tested dependencies

| Dependency | Exact version |
|---|---|
| Node / npm | 22.20.0 / 10.9.3 |
| Next.js | 16.4.6 |
| React / React DOM | 19.3.1 |
| TypeScript | 5.9.3 |
| Tailwind / Tailwind PostCSS | 4.3.5 |
| PostCSS | 8.5.33 |
| React Flow (`@xyflow/react`) | 12.12.1 |
| AJV / lossless-json | 8.20.0 / 4.3.4 |
| Playwright / axe Playwright | 1.65.1 / 4.14.0 |
| json-schema-to-typescript | 16.0.0 |
| Chromium | 159.0.8154.6, Playwright build 1255 |

The [lock](../web/package-lock.json) pins transitive dependencies and integrity hashes. Registry engine/peer metadata was checked and the selected versions actually built. Official setup references: [Next.js](https://nextjs.org/docs/app/getting-started/installation), [Tailwind PostCSS](https://tailwindcss.com/docs/installation/using-postcss), [React Flow](https://reactflow.dev/learn). Native controls avoided extra component dependencies.

## Actual checks

Before edits: **272 passed in 55.75 seconds**. Final commands below all exited 0; timestamps, durations and hashes are in the run manifest.

| Command from worktree root | Result |
|---|---|
| `npm.cmd --prefix web ci --offline --ignore-scripts --no-fund --no-audit` | Fresh locked installation, 95 packages |
| `npm.cmd --prefix web run schemas:check` | Canonical schemas agree |
| `npm.cmd --prefix web run typecheck` | PASS |
| `npm.cmd --prefix web run test:unit` | 8 passed |
| `npm.cmd --prefix web run build` | Production Turbopack build PASS |
| `npm.cmd --prefix web run test:e2e` | 14 passed, 38.7 seconds |
| `.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t05/backend-final.xml` | 277 passed, 50.48 seconds |
| `.venv/Scripts/python.exe -m pip check` | No broken requirements |
| `npm.cmd --prefix web audit --json` | Zero reported vulnerabilities, including dev dependencies |

Playwright starts production Next and disposable real Uvicorn/SQLite on free ports 3000/8000. It does not reuse an operator server. Each run generates an ephemeral token. Browser network is restricted to loopback. Successful responses come from the real API; delayed-response tests hold/release actual responses, and failure tests abort connections. No successful browser diagnosis is mocked. Unit tests separately use synthetic transport controls. Synthetic fixtures use public event test helpers, not the private prototype; production code never reads an oracle.

Install Chromium once with `npx playwright install chromium` from `web`, then run the root-level commands above. The browser launcher currently uses Windows `.venv/Scripts/python.exe`; other operating systems were NOT RUN. Schema generation separately supports a `FLOWTRACE_PYTHON` executable override. Generated fixtures stay under ignored `artifacts/t05/fixtures/`.

The 14 real browser checks cover:

1. D01 JSONL import, four nodes/three edges, finding and exact source/contract reference and excerpt equality; Inventory remains not applicable.
2. D02 JSON import, six nodes/five edges, zero contract violations, observed workflow and honest partial verification scope.
3. Uncaptured body remains insufficient evidence with resolvable references.
4. Deleted-case evidence reports unavailable and clears previous excerpts.
5. Wrong token and backend connection failure never produce a successful case.
6. Late evidence/analysis is discarded after context/session change; storage and cookies contain no token.
7. Concurrent import makes the old revision stale; refresh clears selections.
8. Hostile HTML/script labels render inertly.
9. Keyboard event navigation, inspector focus/Escape return, axe scan, mobile/tablet layout, graph refit and reload token clearance.
10. Finding change cancels pending evidence; workflow roles and root pointers stay accurate.
11. Partial JSONL retains 55 valid rows/one rejection, paginates 50+5, preserves a large integer and remains idempotent.
12. Confirmed case creation recovers after a failed read.
13. Confirmed import recovers after a failed revision read.
14. Late analysis cannot replace a different transaction in the same revision.

## Real captures and reports

Local artifacts are deliberately ignored, not public evidence links. The actual HTML report is `output/playwright/report/index.html`; the JSON report is `artifacts/t05/playwright.json`. Supporting records include `artifacts/t05/accessibility.json`, `browser-version.json`, `contrast.json`, command logs and backend JUnit XML. Screenshot hashes are in the committed manifest.

Real PNGs under `output/playwright/screenshots/`: `d01-investigation`, `d01-transaction-flow`, `d01-understand-it`, `d01-observed-evidence`, `d01-contract-expectation`, `d02-supported-checks`, `insufficient-evidence`, `evidence-unavailable`, `backend-unavailable`, `stale-revision`, `hostile-labels-inert`, `mobile-investigation`. Graph/Understand It crops are real Playwright element screenshots, not mockups. Only synthetic data is visible, after the token input is removed. Desktop, mobile and evidence views were visually reviewed.

## Corrections and limitations

Review corrected mixed-source labeling, stale finding evidence, root-pointer display, numeric rounding, contract-selection mode, write/read recovery and inspector focus. Browser debugging corrected ambiguous locators, UTF-8 punctuation and readable CORS errors. A mobile resize assertion failed against the original layout; the graph now refits and the strengthened assertion passes. Earlier runs were interrupted during locator debugging; one run had 4 passes/3 failures/5 not run before corrections, then 12 passed, then the final 14. The final command runner resumed at browser tests after a session interruption, preserving its five completed command records. Failed attempts are not counted as acceptance passes. Final review strengthened the selector unit test with a schema-valid positive control followed by an identity-only mismatch; the 8 unit tests and type-check were rerun successfully. Runtime code did not change after the full browser/backend gates.

Axe reported zero violations in the exercised D01 state, selected contrast pairs passed, and keyboard flows ran. This is not full accessibility certification. Manual screen-reader, Firefox/WebKit, other operating systems, large-graph performance and T07 full release checks were NOT RUN. Small-screen graph text can require zoom; use the event list. P0 English Technical explanations retain engine wording. Inherited import/schema limits remain. T06 services were not executed; no production fix, deployment or publication is claimed. T06 is ready for a separately authorized start and has not begun.
