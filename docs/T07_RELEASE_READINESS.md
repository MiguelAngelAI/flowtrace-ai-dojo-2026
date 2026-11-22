# T07 local release readiness

**PASS for the documented local P0 release gates.** Verified on November 21,
2026, America/Costa_Rica. This is ready for a local live demonstration, not a
public deployment or a submission receipt. T08/T09 were not started.

Starting clean commit: `5c65b9ee77d9c9cb330a4ed28672e46721e171e5`, branch
`codex/event-20261120`. Main remains
`8fd506fccaa617f0dd47f9db4d455c5e695f044d`. The candidate is the commit containing
this record; its exact SHA is in the accompanying final commit report and ignored
`artifacts/t07/RELEASE_CANDIDATE.json`. The tracked
[verification manifest](evidence/T07_VERIFICATION.json) identifies the tested
source bytes, command times, exit codes and artifact hashes without embedding a
self-referential commit hash. No private pre-event implementation/history was
accessed or imported. Original repositories/backups and the LATE_CAPTURE record
remain unchanged.

## Executed release gates

All final commands exited **0**. No failed, skipped or unexecuted check counts as
a pass. Commands ran from the isolated clean source copy, using its absolute
Python executable; below `.venv/Scripts/python.exe` denotes that interpreter.
The [reproduction procedure](T07_REPRODUCTION.md) covers installation and use.

| Command | Actual final result |
|---|---|
| `.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t07-pytest.xml` | **299 passed, 51.50s**, zero failures/errors/skips |
| `.venv/Scripts/python.exe -m pip check` | No broken requirements |
| `npm.cmd --prefix web run schemas:check` | Canonical Pydantic/TypeScript schemas agree |
| `npm.cmd --prefix web run typecheck` | PASS |
| `npm.cmd --prefix web run test:unit` | **8 passed**, zero skips |
| `npm.cmd --prefix web run build` | Production Next build PASS |
| `npm.cmd --prefix web run test:e2e` | **22 passed, 50.5s**, zero skips |
| `npm.cmd --prefix web run test:e2e -- --config=playwright.t06.config.ts` | **2 passed, 10.5s**, newly executed D01/D02 |
| `.venv/Scripts/python.exe -m flowtrace.demo.run --run-id t07-release` | Actual failing/corrected sandbox execution and investigation assertions PASS |
| `.venv/Scripts/python.exe scripts/t07_performance.py` | Three new 5,000-event cases; all complete import + selected analysis totals under 10s |
| `npm.cmd --prefix web run test:e2e -- --config=playwright.t07.config.ts` | **1 passed, 8.2s** suite duration; 200-event selection-to-render **936.04ms** |

The backend total comprises 109 foundation, 91 intake, 59 transaction, 19
interface, 5 web-boundary, 14 demo, 1 executed-demo SDK and 1 SDK smoke tests.
The three browser suites contain 25 tests, with zero unexpected, skipped or flaky
results. Actual keyboard events, axe checks, hostile-label rendering, stale
selection, interrupted requests and exact observation/contract excerpts are
exercised. No successful browser API result is mocked.

| Mandatory scenario | Executed checks and result |
|---|---|
| D01 | `test_ground_truth_checkout[D01]`, real demo/API/SDK/browser checks: missing currency, four observed nodes, three supported edges; Inventory not applicable |
| D02 | Valid controls and real corrected services: six nodes, five edges, zero false contract violations; separate local integration verification |
| D03 | `test_d03_type_and_constraint`: string amount and minimum variants produce distinct supported violations |
| D04 | `test_d04_error_is_not_automatically_contract_violation`: unsupported 500 differs from a contract-valid observed 422 |
| D05 | `test_d05_unknown_vs_missing` plus foundation controls: unavailable, empty, null and absent expectations remain distinct |
| D06 | `test_d06_candidates_are_never_causality` and negative controls: alternatives/inference never become confirmed causality |
| D07 | Partial JSONL, duplicate keys, timestamps, idempotence, limits, rollback and real-process restart |
| D08 | Retries, duplicate observations, shuffled inputs, timestamp skew and renamed identifiers preserve supported semantics |
| D09 | Environment/case/revision separation, reused roots, conflicting parents, cycles and contradictory off-selection witnesses |
| D10 | Token/Host/Origin, path/URL bundles, external references, redaction, cross-case lookup and MCP failures rejected safely |
| D11 | OAS 3.0/3.1 dialect/direction, internal references, unsupported assertions, ambiguous routes and conflicting expectations |
| D12 | Inert prompt/HTML/Mermaid text, unavailable redacted values and rejected forged verification; browser evidence stays scoped |

Computed saved-fixture edge precision/recall: **D01 3/3, 1.0/1.0; D02 5/5,
1.0/1.0**, zero false positives/negatives. These bounded results do not estimate
production accuracy. Engine code never reads an oracle. The SDK 2.3.0 subprocess
negotiated protocol `2026-07-28`, discovered exactly `load_investigation`,
`investigate_failure`, `get_evidence`, and verified REST parity, protocol-only
stdout, authentication, isolation and backend-unavailable behavior. Executed D01
and D02 separately resolved 21 and 28 evidence references through MCP.

## Release-blocking corrections and security review

| Area | Outcome |
|---|---|
| SDK input errors | The SDK could echo rejected argument values. Adapter failures now return a fixed sanitized error; a real SDK secret-sentinel assertion passes. No separate analysis/SQLite logic was added to MCP. |
| Redaction metadata | Secret-bearing configured pointers now reject the import before persistence. Pointer identity is never rewritten. DB/revision assertions pass. |
| Untrusted processing | Non-backtracking route matching, bounded complete/incomplete PEM scans and non-executed OpenAPI default annotations remove expensive input paths. Supported payload assertions still run; unsupported patterns remain unknown. |
| Correlation cost | Indexed candidate retrieval/cardinality replaces repeated all-pairs work. Full-scope conflicting witnesses remain visible. Unsupported candidate inference is skipped when unconfigured. |
| Contract preparation | Identical contracts are prepared once per analysis, keyed by case/revision/source/binding/digest/exact bytes. No cross-request cache; each payload and evidence reference is still checked. |
| Existing boundaries | Authentication, duplicate/hostile Host/Origin, atomic writes, immutable revisions, upload/node/line limits, malformed JSON/JSONL, external `$ref`, traversal, fixed MCP destination/no redirects, sanitized errors and inert output passed their executed regressions. |

The engine/intake tests deny network access; actual SDK/browser tests permit the
fixed local services required for those checks. No arbitrary URL importer, request
execution API, remote MCP, observability connector or new P1 capability was added.
Read-only independent review found no remaining blocking defect in these changes.

Candidate inventory/pattern review found no production credential or customer
data. Three initial scan hits were reviewed: two synthetic PEM marker tests and
one fictional hostile-path test. No credential file, database or backup artifact
is included in the candidate. This is a scoped source review and pattern scan,
not universal PII/secret detection, a penetration-test certificate, or an audit of
all ignored files on the computer. Existing databases are not retroactively
sanitized by these fixes.

## Dependency identity and vulnerabilities

`httpx2==2.16.2` is the actual distribution/import name, not a typo. Its installed
metadata identifies [Pydantic's httpx2 repository](https://github.com/pydantic/httpx2),
consistent with the [official PyPI release](https://pypi.org/project/httpx2/2.16.2/).
It supplies the real ASGI HTTP transport and is also part of the SDK environment.
Its wheel SHA-256 is
`f05c13aade4c45dbf1c9060647a1058f0acad62398fad96e741269edb33d46f5`;
the registry, existing lock and downloaded wheel agree, and 32 installed package
files match that wheel byte-for-byte. No package was accepted solely because pip
could install it. No dependency/lock changes were needed.

All **48 locked Python versions** matched official PyPI release hashes; their
PyPI vulnerability metadata returned **zero listed advisories** at audit time.
`npm.cmd --prefix web audit --json` exited 0 with **zero reported vulnerabilities**
including development dependencies. This is an advisory snapshot, not proof of
absence of unknown vulnerabilities or a complete dependency-source audit.

## Measured performance

Host: Windows 11 build 26200, AMD Ryzen 5 3600 (6 cores/12 logical processors),
34,267,357,184 bytes physical RAM. Python 3.12.6; Node 22.20.0; npm 10.9.3;
Next 16.4.6; React Flow 12.12.1; Playwright 1.65.1; Chromium 159.0.8154.6.
These are workstation measurements, not a benchmark claim for other machines.

The generated JSONL upload is **1,883,748 bytes**, including its contract:
250 independent transactions × 20 events. A small separate case warms the
process. Each measured run creates a fresh temporary case and computes an
uncached analysis of one selected 20-event transaction.

| Run | Import seconds | Analysis seconds | Total seconds | Process CPU seconds |
|---|---:|---:|---:|---:|
| 1 | 2.0364 | 3.0265 | **5.0629** | 4.8438 |
| 2 | 2.2548 | 3.1403 | **5.3951** | 5.1406 |
| 3 | 2.3937 | 3.1107 | **5.5044** | 5.2344 |

SQLite occupied **15,204,352 bytes** after the warm-up plus three cases. Peak
process RAM was not sampled. No concurrent or uncontrolled load test was run.
JSON arrays can hit the 50,000-node document cap before 5,000 rich events; JSONL
is the documented bounded format used here. The limit was not weakened.

For a separate 200-event transaction: click-to-response **419.71ms**, subsequent
render **516.33ms**, complete click-to-render **936.04ms**. The gate asserts the
complete time under two seconds, then verifies graph zoom and keyboard evidence
inspection. The real screenshot is
`artifacts/t07/fresh/artifacts/t07/graph-200.png` (hash in the manifest). At this
density, fit-all labels require zoom; the event list remains an accessible
alternative. The screenshot is evidence of this run, not a design mockup.

## Clean reproduction and failed attempts

A new source directory was assembled from the public event HEAD plus these
reviewed corrections, without private code/history or an inherited environment.
A fresh Python venv installed all 48 hash-locked wheels; the project was installed
non-editably. All 28 installed Python source modules match the candidate bytes.
`npm ci` installed 95 packages from the existing lock, followed by production
build, authenticated backend/browser/SDK flows, real D01/D02 execution, source and
contract inspection, and restart/rollback tests. A separate PyPI download
successfully retrieved all 48 locked wheels and matched the tested wheelhouse.
No undocumented application repair was needed. Full commands are in
[T07_REPRODUCTION.md](T07_REPRODUCTION.md).

Earlier failed attempts are retained and excluded from acceptance:

- A relative Windows subprocess executable selected the parent venv despite a
  different `cwd`. The parent editable install was restored; all accepted clean
  runs used the fresh interpreter's absolute path.
- The first array workload hit the structural JSON node cap; JSONL satisfies the
  published workload without changing the cap.
- Original 5,000-event totals were **77.557 / 87.703 / 87.718s**, failing R11.
- The first 200-node render was 518.71ms after response, but **2,452.79ms** from
  selection. That full gate failed. Profiling showed repeated contract preparation;
  the stronger full-time assertion now passes after the scoped optimization.
- A Windows BOM encoding error in the new performance spec failed TypeScript.
  UTF-8 was corrected and all affected checks reran successfully.

## P0 acceptance and remaining work

- [x] R01–R05: bounded intake/catalog, deterministic correlation/validation and resolvable findings.
- [x] R06–R08: independent workspace, three real SDK tools with REST parity and Technical Understand It.
- [x] R09 functional execution: real failing/corrected services and ambiguity controls. Timed human rehearsal belongs to T08 and is NOT RUN here.
- [x] R10: exercised local privacy/isolation/security boundaries.
- [x] R11: three import/analysis runs, full 200-event selection/render gate and persistence/restart.
- [x] D01–D12, permutations/renaming, evidence provenance, build/schema checks, browser keyboard journeys, clean project setup and factual event disclosure.

No release-blocking local P0 defect remains in the exercised gates. Limits:
Windows/Python 3.12/Chromium only; third-party desktop MCP clients, manual screen
reader testing, other OS/browser combinations, clean-OS setup and public hosting
were **NOT RUN**. The body-schema/mapping profile, single-operator loopback token,
unsigned local demo reports and conservative uncertainty semantics remain.
No production fix, universal compatibility or multi-user security is claimed.

Before submission/public deployment: confirm organizer rules, deadline/timezone,
pre-existing-work eligibility, registration/team fields, required repository/demo/
video/Marketplace assets and license. Finish separately authorized rehearsal and
packaging, and obtain approval for the exact publication/submission destination.
Public hosting also requires a separate security/deployment design; exposing this
local-token application directly is not a completed production deployment plan.
See [submission requirements](SUBMISSION_REQUIREMENTS.md). No push, merge,
deployment, Marketplace listing or submission occurred.
