# Dojo AI Hackathon 2026 record

Use the [README](../README.md) to run FlowTrace AI and the [development guide](DEVELOPMENT.md)
for current tests. The sections below describe past work. Dates use
America/Costa_Rica (UTC-06:00). The event window ran from November 20, 2026
at 09:00 through November 22 at 23:59.

## Publication and submission

At the start of portfolio maintenance, GitHub served the implementation on
both `main` and `codex/event-20261120` at
[`975495b`](https://github.com/MiguelAngelAI/flowtrace-ai-dojo-2026/tree/975495bf901aeb775cad1524f3221e921ff6285a).
Earlier T00-only branch checks and publication restrictions describe the state
at each review. The owner reports completing the Dojo submission. The repository
contains no organizer receipt or independent confirmation of a Marketplace
listing. The application runs locally.

The [original preparation notes](https://github.com/MiguelAngelAI/flowtrace-ai-dojo-2026/blob/975495bf901aeb775cad1524f3221e921ff6285a/docs/HACKATHON.md#submission-values-and-unresolved-fields)
retain the draft form fields, platform questions and approval sequence.
See [third-party notices](../THIRD_PARTY_NOTICES.md) for distribution considerations.

## Baseline and disclosure

Independent public T00: `8fd506fccaa617f0dd47f9db4d455c5e695f044d`, November 16, 2026.
It contains planning and disclosure, not private prototype implementation.
Planning and a separate private T01 prototype predated the event. Its original
repository/backups and temporal attribution remain separate; its code/history
were not imported into this independent event implementation.

Actual event-start capture: **2026-11-20T17:44:20.159143-06:00, LATE_CAPTURE**.
It is not a backdated 09:00 record. See [PUBLIC_BASELINE](../PUBLIC_BASELINE.md);
the full initial Git/file/version inventory is preserved in the archive's
`docs/EVENT_BASELINE_20261120.md`. The original `PUBLIC_BASELINE.md`, publication
checks and pre-event references also remain byte-for-byte in
[the historical archive](archive/pre-t09.1.jsonl), sourced from
`883450550615b5e89bc431c2428c421bf1d057b3`. Existing authors, dates, parents and
commits remain unchanged. The original private repository and its backups remain separate.

Codex assisted planning, implementation, review, tests and presentation preparation.
The owner selected scope and approvals. Generated explanations are not execution
evidence. Model names requested in a prompt are not independently verified runtime
telemetry. Pre-event work is disclosed and never credited as event implementation.

## Completed implementation and preparation ledger

The commit table below preserves exact identities. Each T01–T09 JSON manifest in
[evidence](evidence/) retains original timestamps, commands, failures, results,
hashes and limitations. Original task narratives are preserved without edits in
[pre-t09.1.jsonl](archive/pre-t09.1.jsonl).

| Commit time (Costa Rica) | Full commit | Result |
|---|---|---|
| 2026-11-16T02:24:53-06:00 | `8fd506fccaa617f0dd47f9db4d455c5e695f044d` | docs: initialize clean T00 public baseline with pre-event disclosure |
| 2026-11-20T17:48:05-06:00 | `8d1b0c5f3f8932eb45b4f61a8bfc93e64fc07526` | docs: capture late Day 1 baseline and prepare event workspace |
| 2026-11-20T18:12:15-06:00 | `9d96f933b653564de7c082d5958b0c5c5c5cbb13` | feat: implement tested T01 deterministic OpenAPI foundation |
| 2026-11-20T18:41:41-06:00 | `19d844f36d47a9357f54df21bfaca48300fefc60` | feat: persist revisioned investigation evidence |
| 2026-11-20T19:11:32-06:00 | `b5831962a5fe5f57ad6d7344b074e70f7537ee6f` | feat: reconstruct transactions from persisted evidence |
| 2026-11-20T20:42:46-06:00 | `cdd71b5c37e836c1b9dda0d621479675974a4221` | feat: expose shared investigations through REST and MCP |
| 2026-11-21T17:36:32-06:00 | `c97360932eb58319a7881a50c9df35518feba19e` | feat: add visual investigation workspace |
| 2026-11-21T17:57:50-06:00 | `c8163458fa1f784cc7fcf375954a863525bf7eae` | feat: refine the investigation workspace |
| 2026-11-21T18:35:59-06:00 | `5c65b9ee77d9c9cb330a4ed28672e46721e171e5` | feat: run failing and corrected checkout demos |
| 2026-11-21T19:16:19-06:00 | `ed232255f09da83f684c8803f4bb862816e4443a` | fix: harden inputs and verify local release gates |
| 2026-11-21T23:20:10-06:00 | `cb9c28a64824b330e2a2e1abd60f39e67145221e` | docs: prepare recorded demo and pitch assets |
| 2026-11-21T23:46:14-06:00 | `883450550615b5e89bc431c2428c421bf1d057b3` | docs: package the release for submission review |
| 2026-11-22T00:20:50-06:00 | `3849b40df8d989b94fd7894b41c62aa1a0b445dc` | docs: simplify project documentation |
| 2026-11-22T02:07:01-06:00 | `ffff7059855cd8921f915a3480a12b36a5706e1a` | docs: finalize branding and narrated release assets |
| 2026-11-22T02:32:24-06:00 | `d364d198878cc521842da5240b4a54a20a0aac1d` | fix: polish public video and pitch closing |
| 2026-11-22T02:43:04-06:00 | `c76eaced643e3f735ec25057d757b71a1659b540` | fix: package the approved public demo media |

T01 established deterministic supported OpenAPI checks; T02 persisted bounded,
redacted revisioned intake; T03 added conservative correlation/workflows; T04
exposed shared REST/MCP; T05 implemented and refined the visual workspace; T06
executed actual failing/corrected bundled services; T07 hardened and measured the
release; T08 produced the recorded demo and editable pitch; T09 prepared a locally
verified reviewer package. P1 repository scanning, Test Lab/request execution,
baseline comparison, extra explanation modes and hosted/multi-user operation
remain outside implemented P0. Cleanup does not start them.

## Evidence and observed results

| Record | Observed scope |
|---|---|
| [T07_VERIFICATION.json](evidence/T07_VERIFICATION.json) | 299 backend tests; 8 frontend units; 22 regular browser journeys, 2 executed-flow journeys, 1 performance journey; security and dependency checks. Three 5,000-event runs: 5.06–5.50s import+analysis; 200-event graph: 936ms. Earlier failed/slow attempts retained. |
| [T08_VERIFICATION.json](evidence/T08_VERIFICATION.json) | Two reset rehearsals with actual SDK calls; 18 screenshots and original browser recordings. MP4 164.011s, 1920×1080/30fps H.264/AAC, synthetic Zira narration; eight-slide editable PPTX and PDF. 81 artifact hashes. |
| [T09_VERIFICATION.json](evidence/T09_VERIFICATION.json) | Fresh source-only installation: 299 backend tests, 8 units, 22 regular + 2 executed-flow browser journeys; real three-tool SDK parity, 21/28 evidence refs for executed cases; 16 preparation commands exit 0. |
| [T09_LICENSES.json](evidence/T09_LICENSES.json) | Dependency/version/license-file inventory; distribution decisions remain partial. |
| [T09_1_VERIFICATION.json](evidence/T09_1_VERIFICATION.json) | New cleanup checks, before/after inventory, archive/source/evidence preservation, isolated regression results and limitations. |
| [T09_2_REGRESSION.json](evidence/T09_2_REGRESSION.json) | Fresh installed source: 299 backend, 8 frontend units, 22 regular + 2 executed-flow browser passes; real MCP parity and 11 standalone sandbox assertions. Two initial port refusals retained separately. |
| [T09_2_MEDIA.json](evidence/T09_2_MEDIA.json) | ElevenLabs narration replacement, rendering/visual checks, source revision and reviewed media before the public closing polish. |
| [T09_3_MEDIA.json](evidence/T09_3_MEDIA.json) | Approved 175.019s public video with no persistent revision badge, updated closing, synchronized captions and matching deck/PDF. Actual decode, playback and visual checks retained. |
| [T09_4_PACKAGE_MEDIA.json](evidence/T09_4_PACKAGE_MEDIA.json) | Exact approved T09.3 MP4/PPTX/PDF/SRT selection and hashes for the completed T09.4 package; post-commit package checks are recorded below and in its sidecars. |

Historical results above retain their original scope; they do not stand in for
checks of later changes. Reports are local and unsigned. Every sandbox success remains
distinct from production verification. Full human listening, spoken five-minute
presentation timing, additional browsers and desktop MCP client hosts remain
NOT RUN. Peak RAM was not measured.

The approved public media are `artifacts/t093/video/flowtrace-ai-public-1080p.mp4`,
its SRT sibling, and `artifacts/t093/deck/FlowTrace-T08-Pitch.pptx` with its PDF
sibling. [T09.4](#t094--final-submission-package) packages these exact assets.
Original T08 media and earlier reviewer ZIPs remain local backups; they are not
overwritten or included as redundant media/packages.

<details>
<summary>Detailed release notes from T09.1 through T09.5</summary>

## T09.1 — documentation cleanup

Status: **completed** for repository cleanup and regression. Local package assembly
and its exact commit/ZIP checksum are recorded by the post-commit sidecars. Started November 22, 2026 from
`883450550615b5e89bc431c2428c421bf1d057b3`, clean event branch.
Scope: canonical documentation, corrected pointers, archive verification,
packaging cleanup and fresh regression; no application feature or dependency change.

The repository had **53 tracked Markdown files**. The final active inventory is
12: README, AGENTS, PUBLIC_BASELINE, HACKATHON_PROGRESS, THIRD_PARTY_NOTICES;
ARCHITECTURE, DEVELOPMENT, HACKATHON and DEMO_SCENARIOS; web DESIGN/PRODUCT;
and the exact Remotion license. The latter files retain concrete demo-root,
entry-point, legal, scenario and UI-maintenance purposes.

All 53 originals are stored byte-for-byte in one JSONL archive, with original path,
source commit, Git blob and SHA-256. This preserves exact commands, dates, failures,
results, old requirements/IDs, JSON examples and historical references without
making obsolete plans active instructions. The 13 original evidence JSON files,
source/tests/fixtures/lockfiles and accepted media remain intact. Two UI guidance
documents occur in the T07 86-file hash map: their original bytes remain in the
archive while current links are updated. The other 84 tested files remain identical.

The replacement package is `artifacts/t09/flowtrace-t091-review.zip`; its adjacent
`.verification.json` records the actual cleaned source commit, bytes and SHA-256
after assembly. A separate `.audit.json` records final inventory/link/media checks.
The ZIP contains source, pinned dependencies, setup/MCP guidance, the synthetic
demo, original verification manifests, accepted MP4/PPTX/PDF/subtitles/screenshots
and the compact historical archive. A duplicate full baseline patch is omitted;
the source snapshot, chronological full commit IDs and archive preserve traceability.
Generated environments, databases, caches, raw private-path logs and private
prototype/backup contents are excluded.

Verified 2026-11-22T00:20:08.528646-06:00: 14 isolated setup/check commands exited 0. Fresh backend:
299 passed, zero failures/errors/skips; frontend: 8 passed; schema parity,
TypeScript and production build passed. Chromium: 22 regular plus 2 actual-flow
journeys passed, zero failures/skips/flaky results. Actual SDK 2.3.0 discovered all
three product tools and matched REST with 21/28 evidence references for D01/D02.
A separate fresh D01/D02 execution passed all eleven harness assertions.

Documentation/archive checks passed; the checker rejected injected broken links,
missing anchors, corrupt archive content, unsafe package paths, credential patterns
and operator paths. Original evidence/media/previous ZIP hashes were rechecked.
The package builder is exercised against the resulting commit before delivery;
post-commit ZIP/smoke results live alongside that ZIP to avoid self-referential hashes.
No application test failed. New performance benchmarking, new media rendering,
full human audio review, desktop MCP host testing and the authenticated Dojo form
were NOT RUN; previous evidence and unresolved boundaries remain explicit.


## T09.2 — release polish

Status: **completed: source and media preparation; publication pending**. Started
`2026-11-22T01:02:28-06:00` from clean
`3849b40df8d989b94fd7894b41c62aa1a0b445dc` on `codex/event-20261120`.
The official name is **FlowTrace AI**; the tagline remains
**Trace it. Understand it. Fix it.** Current documentation, presentation notes
and video metadata use that name. The historical archive, pre-event disclosure,
original evidence and main baseline remain unchanged.

The editorial pass clarified setup and shared-engine explanations and corrected
invalid-token troubleshooting to the actual `403` response. The application and
its locks are unchanged. Twelve Markdown files remain active. The new packager
accepts a committed four-asset media manifest, verifies replacement hashes and
containment, and includes the latest portable regression evidence. It preserves
previous ZIPs and excludes temporary audio, credentials and intermediate renders.

Fresh installation passed 299 backend tests, eight frontend units, schema/type
checks, production build and 22 regular plus two executed-flow Playwright journeys.
Actual SDK 2.3.0 calls matched REST with 21/28 evidence references; the standalone
sandbox passed eleven assertions. Two initial browser starts refused Remotion's
occupied port 3000, then passed after rendering ended. The final renderer uses
3100. No application correction was needed. Full commands, exits, failures and
hashes are in [the regression record](evidence/T09_2_REGRESSION.json).

The eight-slide editable deck retains its design and four original screenshots;
its cover and current speaker references were corrected. All eight exported PDF
pages were inspected. The final recorded demonstration still shows application
revision `ed232255f09da83f684c8803f4bb862816e4443a`; its tested code remains identical.
Original T08 media and the new silent fallback remain local backups.

### Narration and distribution

The owner connected the official ElevenLabs MCP through native Codex OAuth.
The provider reported active Starter at generation. Ten exact-script takes used
premade **River**, `eleven_multilingual_v2`, followed by Scribe v1 transcription.
Observed usage reached **2,631 of 40,000 credits**, with no overage. The first
estimate unexpectedly created an unused provider draft without generating audio
or reporting a charge; it was left intact. No API key was copied or committed.

All 383 provider word timings matched the reviewed script without fuzzy text
substitution. Six end times needed recorded adjustments below 0.5 ms to account
for ASR rounding against decoded PCM duration. New scene lengths and subtitles
follow actual audio. The offline importer forces MP3/file-only decoding with a
runtime bound; a disguised playlist test was rejected with zero HTTP requests.
Original Zira audio remains separate from `public/audio-elevenlabs`.

The [media manifest](evidence/T09_2_MEDIA.json) identifies final files, checks and
hashes; [release verification](evidence/T09_2_VERIFICATION.json) records licensing,
security and preservation. Full human listening and a real-time human playback
review remain **NOT RUN**. Automated full-stream decode, timing assertions and
sampled visual inspection do not substitute for that listening review.

The committed source/media gates passed: 16 offline narration-import tests and
9 packaging tests; one Windows symlink-permission check was skipped, not passed.
The final video is 175.019 seconds at 1920x1080/30 fps with H.264/AAC audio.

The post-commit reviewer ZIP is `artifacts/t09/flowtrace-t092-review.zip`. Its adjacent
`.verification.json` and `.audit.json` record the exact post-commit source SHA,
ZIP size/hash, CRC and extracted-package checks. Previous T09/T09.1 packages are
preserved. Public GitHub/media hosting and Dojo/Marketplace submission require
separate approval; [third-party notices](../THIRD_PARTY_NOTICES.md) retain the
remaining platform and owner entitlement decisions.

## T09.3 — public video polish

Status: **completed: local media verified; publication pending**. Started from clean
`ffff7059855cd8921f915a3480a12b36a5706e1a` on `codex/event-20261120`.
Removed the persistent build/revision badge and replaced the closing card with
FlowTrace AI, its tagline, product description, interfaces and intended users.
The same ElevenLabs River voice replaces only the closing narration; scenes
01–09, their captures, narration and timing are preserved. Disclosure and
revision provenance remain in this record and the description draft below.

The pitch cover/closing received matching wording changes. Original pre-event
disclosure remains in speaker notes; the other six slides and all four product
captures are unchanged. T09.2 videos, deck, PDF and ZIP remain preserved.
At T09.3 completion, its files were separate reviewed replacements; the T09.2 ZIP
retained its earlier media. T09.4 subsequently packaged the approved replacements.

The [media verification](evidence/T09_3_MEDIA.json) records the new 175.019-second,
1920x1080/30 fps MP4, deck/PDF, hashes and commands. Complete audio/video decoding,
all 5,250 badge-region frames, 372 caption intervals and actual Chromium playback
at three positions passed. Decoded audio for the first 160 seconds is byte-identical.
Twelve video samples and the changed deck pages were visually reviewed. Full human
listening remains NOT RUN. Video TypeScript, 16 offline narration tests and
documentation/archive checks passed; no application regression rerun was needed
for these media-only edits.

Video description draft:

> FlowTrace AI: Trace it. Understand it. Fix it. Evidence-driven API investigation through a standalone workspace and MCP. This recorded demonstration uses authentic captures of an executed synthetic sandbox scenario. The corrected-flow assertions verify that local sandbox; production behavior remains untested. Planning and a separate private prototype predated the event. Their code/history was not imported into the independent event implementation. Codex assisted development and presentation. Recorded application revision: ed232255f09da83f684c8803f4bb862816e4443a.

## T09.4 — final submission package

Status: **completed locally**. Source commit
`c76eaced643e3f735ec25057d757b71a1659b540` changed only the packager's approved
media directories and [selection manifest](evidence/T09_4_PACKAGE_MEDIA.json).
It packages the four exact T09.3 media assets; nothing was rendered again.
Application, tests, prior evidence, baseline and history were preserved.

`artifacts/t09/flowtrace-t094-final.zip`: **52,307,529 bytes**, SHA-256
`5e1cbf0167696637f95c1ab8d727fb4e7c2813c34da5acd5e4f07cf7b469927e`.
Adjacent `.verification.json` and `.audit.json` verify CRC, 242 manifest hashes,
243 total entries and 151 source files matching the Git snapshot. Previous ZIPs
remain intact; private paths, credentials, backups and environments are excluded.

Extracted-source smoke at `2026-11-22T02:44:36.421129-06:00` passed **308 tests**
with **1 Windows symlink-permission skip**, zero failures/errors. Actual SDK 2.3.0
stdio matched REST with 21/28 D01/D02 evidence references; a fresh standalone
D01/D02 run passed all **11 sandbox assertions**. Commands, exit codes and hashes
are in `artifacts/t094/package-smoke-results.json`. The pinned T09.2 Python
environment was reused with parent/child extracted-source imports asserted.
Frontend/build/browser checks were NOT RUN again. No publication occurred.

## T09.5 — repository audit

Status: **documentation audit completed; package checks recorded separately**.
On November 22, 2026, the audit started from clean commit
`c76eaced643e3f735ec25057d757b71a1659b540`. The [per-file record](evidence/T09_5_AUDIT.json)
covers all twelve source Markdown files plus the ZIP entry point. None was empty
or an unresolved placeholder; all were retained for their documented purpose.

This ledger owns current disclosure, baseline, AI methodology and progress.
Root compatibility pointers were shortened; README now explains create/import;
development and legal notes identify the approved media. Code, tests, locks,
original evidence and media are unchanged. No license or publication was added.
The audit records actual link/archive, notice, history, selector and bounded
secret-scan results. The selector suite passed 9 tests with one Windows skip.

The final reviewer ZIP used commit `975495bf901aeb775cad1524f3221e921ff6285a`
and the unchanged `T09_4_PACKAGE_MEDIA.json`. Its verification and audit sidecars
beside `artifacts/t09/flowtrace-t095-final.zip` and the extracted-source smoke
report in `artifacts/t095/package-smoke-results.json` stayed outside Git.
The audit did not rerun installation, browser tests, rendering or human listening.

</details>

## Historical reproduction

<details>
<summary>Performance, recording and reviewer package instructions</summary>

These procedures describe the event checkout. Use an isolated copy of the
recorded revision with the original local assets. The public source tree
excludes the full recordings and private inputs.

### T07 measurements

Historical T07 measurements used 5,000 JSONL events (250 transactions × 20),
1,883,748 uploaded bytes plus the contract. Three warm runs took 5.06–5.50 seconds
for import+analysis, with import 2.04–2.39s and analysis 3.03–3.14s.
The 200-event Chromium graph took 936 ms click-to-render on the measured machine.
These are local observations, not production guarantees or new T09.1 benchmarks.
Peak RAM was not measured; the SQLite file reached 15,204,352 bytes after warmup
and three cases. Early slow/failed runs remain in the original evidence.
Use [t07_performance.py](../scripts/t07_performance.py) and the T07 Playwright
config only in a fresh output environment when benchmarking again.

### T08 rehearsal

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

### Presentation source and package rebuild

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

To reproduce the T09.5 source selection, use its exact commit with the approved local assets.

```powershell
.venv/Scripts/python.exe scripts/t09_package.py --ref 975495bf901aeb775cad1524f3221e921ff6285a --media-manifest docs/evidence/T09_4_PACKAGE_MEDIA.json --output artifacts/t09/new-review-name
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

### Historical documentation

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

</details>

## Portfolio maintenance

**P01, December 22, 2026, completed after the event.** The portfolio refresh
started from `975495b`. It uses the Trace identity from the T09.7 brand kit
and three unchanged Playwright captures from T08 run 1 at `ed23225`. The
[original manifest](evidence/T08_VERIFICATION.json) records their SHA-256 hashes.
The [social preview](assets/social-preview.png) uses the same banner artwork.
Codex assisted the documentation, asset preparation and verification.

The first Windows checkout converted the generated schemas to CRLF, which
failed the byte comparison. Pinning LF for those two files fixed the check
without changing either blob. Verification covered a fresh install, 308 backend
passes (one Windows symlink permission skip), eight web unit tests, type-check,
production build, 22 browser tests, two executed checkout journeys and real
stdio parity. The local run summary is `artifacts/p01/verification.json`.
