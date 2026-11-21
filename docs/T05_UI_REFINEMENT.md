# T05 visual refinement and interaction verification

User request: make the existing workspace feel like a paid product while keeping every visible feature functional. This is a T05 follow-up, not authorization for T06, hosting or publication. Starting clean event commit: `c97360932eb58319a7881a50c9df35518feba19e`.

## Design and implementation plan

The existing dark developer-tool identity, REST contracts and evidence semantics remain authoritative. A visual-only recolor would leave the competing controls and long reading path; a new multi-page navigation would add unnecessary scope. The selected refinement groups case management, reduces persistent chrome, gives the transaction canvas and Understand It clearer hierarchy, and improves the exact-source inspector. No decorative navigation, fake actions, invented measurements or diagnosis rules.

- [x] Refine `web/components/` and shared CSS: compact header/session, collapsible case management, clear selected case, coherent icons, restrained surfaces, source-role and finding emphasis. Add tested case-ID copy with an honest failure state.
- [x] Keep all existing behavior, error and uncertainty journeys. Add real browser checks for graph controls/edges, case reopening/revision/session switching, contract selection, custom redaction, catalogs and evidence pagination/retry where visible.
- [x] Save new real screenshots/reports separately so original T05 evidence remains intact. Run schema check, unit tests, type-check, production build, browser journeys and applicable backend regressions; review keyboard, contrast, responsive and zoom behavior.
- [x] Inspect the rendered result, resolve review findings, record actual results and limitations, scan the named diff and commit locally. Leave main, original repositories and private prototype untouched. Stop before T06.

Use the existing pinned Next.js/TypeScript/Tailwind/React Flow stack. No dependency additions. Layout must preserve an accessible equivalent for the graph and exact evidence/source references. Imported text remains escaped. Tokens remain memory-only. Prior pre-event disclosure and LATE_CAPTURE record remain unchanged.

## Executed result

Status: completed / PASS for this T05 refinement. Verified at `2026-11-21T17:56:07.119611-06:00`, America/Costa_Rica. Code review corrections and every final command below were executed before the local commit. The commit is reported separately; existing history is not amended.

The workspace now has compact case/session controls, consistent native controls and authored stroke icons, stronger typography, visible disclosure states and a wide layout that puts Understand It beside the flow. The selected finding exposes its original engine contract keyword and pointers. The transaction summary remains expandable; repeated verification copy is reduced without changing meaning. Graph placement is sorted by timestamp/label/ID within service columns, with all nodes and causal relationships unchanged. Case-ID copy has a selectable keyboard fallback when clipboard access fails. Retrying evidence restores focus so Escape still returns to the original trigger. No backend or dependency changes.

## Actual verification

| Command | Result |
|---|---|
| `npm.cmd --prefix web run schemas:check` | PASS, canonical schemas agree |
| `npm.cmd --prefix web run typecheck` | PASS |
| `npm.cmd --prefix web run test:unit` | 8 passed |
| `npm.cmd --prefix web run build` | Production build PASS |
| `npm.cmd --prefix web run test:e2e` | 22 passed in 57.5 seconds |
| `.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t05-refinement/backend.xml` | 277 passed in 57.92 seconds, including actual MCP SDK subprocess regressions |
| `.venv/Scripts/python.exe -m pip check` | No broken requirements |
| `npm.cmd --prefix web audit --json` | 0 reported vulnerabilities |

All eight commands exited 0. Browser tests ran against production Next, real local REST and temporary SQLite, not mocked successful diagnoses. Browser version remains Chromium 159.0.8154.6 with Playwright 1.65.1, on Windows/Node 22.20.0. No dependency or lock changed. [Machine-readable verification](evidence/T05_UI_REFINEMENT.json) records exact times, results, inventory and hashes.

The original 14 journeys remain green. Eight additional journeys exercise copying/reopening a historical revision, graph zoom/pan/fit bounds and relationship evidence, keyboard evidence retry, session switching and explicit contract selection, 50+5 operation pagination, custom redaction and evidence-reference paging, clipboard failure with a selectable field and responsive reflow, entry/empty/rejected-import states, and HTTP examples excluded from observed transactions. Some journeys cover multiple controls. These are representative functional assertions, not proof of every possible input combination.

Clipboard success uses the actual browser clipboard; the denial branch deliberately injects a rejected clipboard call. API failures deliberately abort connections. Delayed success responses originate from the actual backend. No source content or successful diagnosis is fabricated. Existing malicious-label, identity, stale-response, secret-storage and source/contract provenance checks remain in the suite.

Axe found 0 violations in the exercised D01 state. Sampled text contrast: 7.27:1 to 14.86:1; control border 3.38:1; graph edge 7.58:1; focus 11.45:1. Desktop, mobile and entry captures were inspected. Keyboard focus/return, CSS zoom at 2x and a separate 640x450 CSS reflow viewport passed. This does not claim a manually operated browser zoom or screen-reader test. Impeccable's changed-file detector reported no findings; rendered review and executed assertions remain the quality evidence.

## Captures and reproduction

Set `$env:FLOWTRACE_E2E_RUN='t05-refinement'` before `npm.cmd --prefix web run test:e2e` to keep output separate from the original run. Run names accept lowercase letters, digits and hyphens only. The test suite starts/stops its own fixed-local servers and generates an ephemeral token; ports 3000/8000 must be free.

The actual report is `output/playwright/t05-refinement/report/index.html`; JSON/logs/JUnit/contrast records are under ignored `artifacts/t05-refinement/`. Fifteen real Playwright PNGs are under `output/playwright/t05-refinement/screenshots/`, including D01/D02, Understand It, exact observation/contract evidence, mobile, entry, empty case and failed import. Screenshots contain synthetic data only; the entry image asserts an empty token field, and all authenticated captures remove the field. All original 12 T05 screenshot hashes were rechecked and remain unchanged.

## Review and limitations

A read-only reviewer identified hidden token instructions, a keyboard-inaccessible clipboard fallback, lost focus on retry, absent disclosure chevrons, stale copy feedback and weak fit/zoom assertions. All were corrected and relevant browser assertions passed. The new copy test first failed because its control did not exist, then passed after implementation. One test-discovery attempt failed on a missing brace in a synthetic example; it was corrected. The final runner stopped while printing a successful build because its Windows console encoding rejected a glyph; its saved exit-0 result was preserved, UTF-8 output was configured and the remaining commands ran. Earlier 20-test and focused five-test successes are not added to the final unique count.

Limitations remain: local-only P0 interface; Chromium/Windows only; English Technical explanations; manual screen-reader, other browser engines, large-graph performance and T07 full-release checks NOT RUN. Dense mobile graphs may require zoom or the equivalent event list. Saved observations do not execute services or prove a production fix. No T06, remote hosting, frontend diagnosis, private-prototype access, push, merge, deployment or publication occurred.
