# Development and reproduction

## Environment and setup

The tested platform is Windows 11 x64, Python 3.12.6 and Node 22.20.0 / npm 10.9.3.
Install the pinned dependencies in the [Python lock](../requirements-win-py312.lock)
and [web lock](../web/package-lock.json). The [README](../README.md)
contains the complete first-install and dashboard startup sequence. Python
installation includes the official MCP SDK and test tools. Install browser support
from `web/` with `npx.cmd --no-install playwright install chromium` if absent.

For editable development after installing locked dependencies:
`.venv/Scripts/python.exe -m pip install --no-deps --no-build-isolation -e .`.
Use `npm.cmd --prefix web run dev` for frontend development; use `build` then
`start` for review/testing. Regenerate DTO types with
`npm.cmd --prefix web run schemas` only after changing canonical Pydantic models.
The JSON schemas are exported by [export_web_schemas.py](../scripts/export_web_schemas.py).

Run commands from the source root unless stated otherwise. Use the environment's
absolute Python executable when launching it from an automation wrapper or another
directory; a relative path previously selected the wrong environment on Windows.
Backend/MCP must share the same strong private token. Keep it out of source,
logs, screenshots, shell transcripts and committed client configuration.

## Verification

Run servers/tests sequentially when they use ports 8000/3000. Helpers refuse
occupied ports; stop your own demo normally instead of killing an unknown process.

```powershell
.venv/Scripts/python.exe -m pip check
.venv/Scripts/python.exe scripts/check_repository_docs.py
.venv/Scripts/python.exe -m pytest -q
npm.cmd --prefix web run schemas:check
npm.cmd --prefix web run typecheck
npm.cmd --prefix web run test:unit
npm.cmd --prefix web run build
npm.cmd --prefix web run test:e2e
npm.cmd --prefix web run test:e2e -- --config=playwright.t06.config.ts
```

The backend suite includes actual MCP stdio and REST parity, executed D01/D02,
negative controls, token/Host/Origin, internal refs, redaction, source isolation,
import rollback/restart, conflicts/retries/skew and schema support. The regular
browser suite covers import, graph, keyboard/evidence selection, unknown/error
states and accessibility checks; T06 adds the actual failed/corrected service flow.
Use [scenario gates](DEMO_SCENARIOS.md) to choose focused checks after code changes.

The browser/demo tests write local evidence under `artifacts/` and
`output/playwright/`. Some helpers retain historical fixed output names.
**For a release rerun, use a fresh source copy with its own environment,
dependencies and output directories.** Do not rerun over accepted capture/report
directories. `FLOWTRACE_E2E_RUN` can label the regular browser output but does not
redirect every T06/T07 helper. T09.1 follows the isolated-copy approach.

All engine tests are offline except explicitly allowed fixed-loopback SDK/demo
calls. They use synthetic data and disposable databases. Automated checks do not
certify all browsers, desktop MCP hosts, assistive technologies or production
security. No passing count can be inferred from these instructions; actual runs
are recorded in [the event ledger](HACKATHON.md) and verification JSON.

## D01/D02 and a presenter rehearsal

`.venv/Scripts/python.exe -m flowtrace.demo.run` executes both bundled flows and
prints a new report location. Add `--run-id <new-lowercase-label>` for a stable
new name. Existing output directories are rejected. Add `--serve`, after setting
`FLOWTRACE_LOCAL_TOKEN`, to expose those cases at the fixed local backend while
the UI runs as described in the README.

D01 omits currency when Orders calls Payments; Payments returns 422 and Orders
returns 502. Inspect the request discrepancy at `/currency`, whose executed
contract constraint is `/components/schemas/Input/required/2`. The foundational
fixture's Payment-schema pointer differs; do not substitute one for the other.
There are four observed nodes and three supported edges. Inventory is not applicable.

D02 changes the bundled mapping, resets service state and actually executes again:
six observations/five edges, no supported schema violations, and separate passed
sandbox integration assertions. Reports identify actual execution times separately
from synthetic event timestamps. The local unsigned report is not imported as
proof of a fix; UI/MCP retains `not_tested / schema_only`.

For the recording workflow, build the UI first, choose a new session, then run:

```powershell
$env:FLOWTRACE_T08_SESSION = 'review-' + (Get-Date -Format 'yyyyMMdd-HHmmss')
$env:FLOWTRACE_T08_RUN = 'run-1'
npm.cmd --prefix web run test:e2e -- --config=playwright.t08.config.ts
```

The capture journey starts fresh bundled cases and a missing-ID control, exercises
the UI and invokes the actual SDK during the same live backend session. For a
second independent reset use `run-2`. Accepted historical captures are kept at
`artifacts/t08/captures/final/run-1/` and `artifacts/t08/captures/guarded/run-2/`;
new sessions must not overwrite them.

For manual presentation use a new session/run label, set a private
`FLOWTRACE_E2E_TOKEN`, copy it privately to the clipboard, and run
`.venv/Scripts/python.exe scripts/t08_browser_backend.py`. Start the UI separately,
paste the token and clear the clipboard. The helper prints cases, records the
execution and owns a temporary database until shutdown. While it runs,
`.venv/Scripts/python.exe scripts/t08_sdk.py` exercises the same cases using the
same session/run/token environment.

A five-minute sequence: introduce the case (30s), D01 graph (35s), exact request
and contract evidence (45s), Understand It and conditional Inventory (45s),
missing-ID uncertainty (30s), freshly executed D02 and separate assertions (55s),
actual SDK parity (35s), scope/disclosure (25s). The full original narration is
retrievable as `docs/t08/LIVE_DEMO.md` from the historical archive. A timed human
delivery and full listening review remain NOT RUN. When using offline video,
PDF or SDK output, identify it as a timestamped recording, not a live call.

## MCP

Configure a stdio-capable client to launch an **absolute** installed interpreter
path with `["-m", "flowtrace.mcp.server"]`. Supply
`FLOWTRACE_BACKEND_URL=http://127.0.0.1:8000` and the private
`FLOWTRACE_LOCAL_TOKEN` used by the already-running backend via the client's
private environment/secret mechanism. Do not share a JSON config containing the
token. The adapter cannot create a hosted backend or accept another destination.

The tools accept one named `request` object. Example loading the bundled sample:

```json
{"request":{"bundle_id":"foundation-demo"}}
```

The backend loads the bundled synthetic foundation case idempotently under that
fixed ID; arbitrary bundle names are rejected. Alternatively load a
returned case ID, and request its transaction catalog at the desired revision.
Pass that catalog's selector to `investigate_failure`, then its evidence IDs to
`get_evidence`. Both require the same case/revision. Do not guess IDs, mix
revisions or accept an envelope whose `error` is populated.

[transport.py](../backend/flowtrace/domain/transport.py) and
[T04_SCHEMAS.json](evidence/T04_SCHEMAS.json) define exact fields and bounds.
[The SDK smoke](../scripts/mcp_smoke.py) exercises a foundation probe, not the three
product tools. [The recorded-case client](../scripts/t08_sdk.py) is the product example;
`.venv/Scripts/python.exe -m pytest -q tests/test_interfaces.py tests/test_demo_interfaces.py tests/test_mcp.py`
runs actual transport and sandbox parity checks. Python SDK 2.3.0 was tested;
desktop host setup varies and remains unverified.

## Performance and troubleshooting

Historical T07 measurements used 5,000 JSONL events (250 transactions × 20),
1,883,748 uploaded bytes plus the contract. Three warm runs took 5.06–5.50 seconds
for import+analysis, with import 2.04–2.39s and analysis 3.03–3.14s.
The 200-event Chromium graph took 936 ms click-to-render on the measured machine.
These are local observations, not production guarantees or new T09.1 benchmarks.
Peak RAM was not measured; the SQLite file reached 15,204,352 bytes after warmup
and three cases. Early slow/failed runs remain in the original evidence.
Use [t07_performance.py](../scripts/t07_performance.py) and the T07 Playwright
config only in a fresh output environment when benchmarking again.

| Symptom | Check |
|---|---|
| 403 / authentication rejected | Use the same token in backend, UI and MCP; clear/re-enter the browser session after token rotation. Also check Host/Origin below. |
| Host/Origin rejected | Exact local host/port; no public tunnel, proxy or alternate backend destination |
| Server cannot bind | Stop your own server using that port; tests intentionally do not reuse it |
| Revision conflict | Reload current revision before importing; do not retry against a stale base |
| No transaction or uncertain relation | Inspect capture states, bindings and conflicting/missing identifiers; never invent IDs |
| No body verdict | Read the unsupported-schema/availability explanation, content type and selected contract |
| Invalid cursor | Reload the catalog for the same case/revision; rotated tokens invalidate cursors |
| Demo refuses root or output | Run beside pyproject.toml and PUBLIC_BASELINE.md; select a fresh run ID |
| Python import/version mismatch | Use the installed environment's absolute executable and rerun pip check |
| Browser cannot start | Install the pinned Playwright Chromium and use the built UI |
| Recording assets absent | A source checkout has editable source, not ignored accepted recordings; use the reviewer package or record new sessions |

## Presentation source and package rebuild

The approved public MP4, PowerPoint/PDF and subtitles are recorded in
[T09_3_MEDIA.json](evidence/T09_3_MEDIA.json); their package paths and exact hashes
are selected by [T09_4_PACKAGE_MEDIA.json](evidence/T09_4_PACKAGE_MEDIA.json).
[T08_VERIFICATION.json](evidence/T08_VERIFICATION.json) preserves the original
rehearsals and captures. Do not regenerate accepted assets merely to rebuild a
submission ZIP. New narration or captures require a new review and hash manifest.
Distribution is subject to [third-party and narration decisions](../THIRD_PARTY_NOTICES.md).

Video source is in `presentation/t08/video/`; its dependencies are isolated from
the application. Use `npm.cmd ci` and `npm.cmd run lint` there. Preview with
`npm.cmd run dev -- --port=3100`. Pass `--port=3100` explicitly to render commands
as well; the default can occupy the browser-test port 3000. Always choose a new render path.
The legacy `npm run render` and Zira narration helper target the original output;
do not run them over accepted assets.

The original storyboard is archived as `docs/t08/VIDEO_PLAN.md`. Editable scene
timing, JSX and captions remain in the project. The reviewed replacement script
is [narration-en.json](../presentation/t08/video/narration-en.json); current scene
lengths and subtitles follow the generated audio and actual ASR word timings. The offline
[ElevenLabs importer](../presentation/t08/video/scripts/import-elevenlabs.py)
accepts authorized per-scene audio/alignment responses and creates a separate
candidate. Use `--timing-format transcript` for the actual MCP/Scribe MP3 and
word-timing files. It cannot authenticate, generate speech or certify voice rights.
Run it with `--help` for the required paths. Current narration uses
`public/audio-elevenlabs` for scenes 01–09 and `public/audio-public` for the revised
closing scene 10; the legacy helper rejects both directories before writing.
Original Zira files and private
provider responses stay outside Git and the reviewer ZIP. A rerender requires
the actual local capture/audio assets, not just the source checkout.

Deck source is `presentation/t08/deck/slides.json`. With installed PowerPoint,
run from root, choosing a fresh output:
`powershell.exe -NoProfile -ExecutionPolicy Bypass -File presentation/t08/deck/build.ps1 -CaptureDir artifacts/t08/captures/final/run-1 -OutputDir artifacts/t08/deck/rebuild-1`.
Use its [package verifier](../presentation/t08/deck/verify_package.py) and inspect
all rendered slides, editable text, notes and screenshot hashes. Do not replace
the approved T09.3 PPTX/PDF without a new evidence record.

To package a validated local commit with available accepted local assets:

```powershell
.venv/Scripts/python.exe scripts/t09_package.py --ref HEAD --media-manifest docs/evidence/T09_4_PACKAGE_MEDIA.json --output artifacts/t09/new-review-name
```

The packager refuses existing outputs, checks source/accepted asset hashes,
collects source/locks/evidence/approved media and writes a ZIP plus a verification
sidecar. The media manifest must be committed with the reviewed hashes; it selects
only the four approved deliverables and rejects linked/escaping replacements.
It does not publish. The sidecar records exact source commit, inventory,
CRC verification, size and SHA-256. Keep the prior ZIP until replacement validation.
No virtual environment, dependencies, database, credentials, private prototype or
duplicate baseline patch is distributed. Original reports are preserved in one
historical archive, not dozens of active planning pages.

## Historical documentation

[pre-t09.1.jsonl](archive/pre-t09.1.jsonl) contains all 53 original Markdown files
from commit `883450550615b5e89bc431c2428c421bf1d057b3`. Each record stores original
path, commit, Git blob ID, SHA-256 and exact UTF-8 content, including line endings.
It is historical data, not a current instruction file. Inspect one record without
loading the whole archive into an agent's context:

```powershell
.venv/Scripts/python.exe scripts/check_repository_docs.py --history docs/T07_RELEASE_READINESS.md
```

This writes that original text to stdout. Original Git commits remain accessible
as well. The documentation checker validates archive hashes and current local
Markdown links. Historical paths inside archived content and immutable evidence
are intentionally retained as references to the original revision.
