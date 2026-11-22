# Hackathon record and submission status

All event times use America/Costa_Rica (UTC−06:00). The user-supplied window is
November 20, 2026 at 09:00 through **November 22, 2026 at 23:59**.
This is an evidence-backed local record, not proof of organizer eligibility or a
submission receipt. No publication or submission was performed by T09.1.

## Baseline and disclosure

Independent public T00: `8fd506fccaa617f0dd47f9db4d455c5e695f044d`, November 16.
Planning and a separate private T01 prototype predated the event. Its original
repository/backups and temporal attribution remain separate; its code/history
were not imported into this independent event implementation.

Actual event-start capture: **2026-11-20T17:44:20.159143-06:00, LATE_CAPTURE**.
It is not a backdated 09:00 record. See [PUBLIC_BASELINE](../PUBLIC_BASELINE.md);
the full initial Git/file/version inventory is preserved in the archive's
`docs/EVENT_BASELINE_20261120.md`. Existing authors, dates, parents and commits
remain unchanged. The event branch is `codex/event-20261120`; main remains T00.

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

Historical results above retain their original scope; they do not stand in for
T09.1 reruns. Reports are local and unsigned. Every sandbox success remains
distinct from production verification. Full human listening, spoken five-minute
presentation timing, additional browsers and desktop MCP client hosts remain
NOT RUN. Peak RAM was not measured.

Accepted deliverables remain at `artifacts/t08/video/flowtrace-demo.mp4`,
`artifacts/t08/deck/v5/FlowTrace-T08-Pitch.pptx` and its PDF sibling.
The original source package `artifacts/t09/flowtrace-t09-review.zip` and sidecars
remain local backups. They are not overwritten or included as redundant ZIPs.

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


## GitHub and publication boundary

A fresh T09.1 read-only `git ls-remote --heads --tags` found only
`refs/heads/main` at `8fd506fccaa617f0dd47f9db4d455c5e695f044d` in
[the public repository](https://github.com/MiguelAngelAI/flowtrace-ai-dojo-2026).
The implementation is still local. No remote was added or changed.

After final user approval, publish only the exact reviewed event commit to
`refs/heads/codex/event-20261120` in that repository. An optional
`t00-public-baseline` tag at the full T00 SHA requires inclusion in that approval.
Use a normal non-force push, then verify anonymous URL, branch SHA and inventory.
Main integration is a separate approved action preserving history; no squash,
rebase, force push or backdating is prepared. The local reviewer package does not
authorize any of these external mutations.

## Submission values and unresolved fields

T09's public HTTP review found the event deadline, registration cutoff, team and
Marketplace statements in [Dojo's event page](https://www.trydojo.io/hackathons/dojo-ai-hack)
and its deployed form/localization code. Exact retrievals/hashes remain in the
original T09 evidence and archive. T09.1's browser-readable retrieval returned
generic public site text; it did not reconfirm event-specific form configuration.
**The authenticated active form, registration/team/captain status, eligible track,
custom questions and final terms remain unverified.** Historical default form
fields are preparation evidence, not proof of current event requiredness.

| Field | Prepared value / missing action |
|---|---|
| Name | FlowTrace AI, temporary name; owner confirms |
| Track | Select an actual eligible track after checking the active form |
| Platform | Web: local dashboard with Python backend and stdio MCP |
| Description | The 452-character prepared text below; historical default limit 500 |
| Logo | Approved original logo missing; historical default required it when enabled, ≤5 MiB PNG/JPEG/WebP/SVG |
| Banner | Dedicated approved banner missing; historical default required it when enabled, ≤10 MiB |
| Demo video URL | Missing: local 164s MP4 exists; rights review and explicit upload approval required |
| Pitch deck URL | Missing: local PPTX/PDF exists; approve hosting and verify viewer access |
| Live app URL | No hosted app; leave blank if permitted, never enter localhost as public delivery |
| Technologies | Python, FastAPI, Pydantic, SQLite, OpenAPI, JSON Schema, MCP Python SDK, Next.js, React, TypeScript, Tailwind CSS, React Flow, Pytest, Playwright |
| GitHub repository | Existing URL above; publish approved implementation and verify anonymous visibility first |
| Social links | Leave empty unless owner supplies approved links |
| Marketplace category | Proposed Tool, subject to active form and owner confirmation |
| Tagline | Trace it. Understand it. Fix it. |
| Custom questions / terms | Unknown until active authenticated form is reviewed |

Prepared description:

> FlowTrace AI helps developers and IT analysts investigate failed API transactions from imported JSON/JSONL evidence and OpenAPI contracts. A deterministic Python engine reconstructs supported relationships, identifies contract discrepancies and explains what is verified or still unknown. Explore the same revisioned case in a standalone visual workspace or through three MCP tools. The demo executes a failing and corrected three-service sandbox flow.

For longer answers: users are developers/integration/support analysts; the
differentiator is an inspectable observation/expectation/uncertainty handoff across
one deterministic visual and MCP engine. There are no measured adoption, revenue,
accuracy or productivity claims. Explain pre-event work and Codex assistance as
above. The complete original adaptable submission copy is archived under
`docs/T09_SUBMISSION_DRAFT.md`.

## Decisions before external actions

[THIRD_PARTY_NOTICES](../THIRD_PARTY_NOTICES.md) consolidates the license review.
No FlowTrace license was selected. Remotion eligibility, Windows/Office entitlement
and organizer/Marketplace distribution terms remain owner decisions. Public
redistribution permission for the actual Microsoft Zira Desktop narration has
not been established; clear it or replace the narration before hosting that MP4.
Azure TTS terms do not establish rights for this different desktop voice.

Remaining sequence: confirm those decisions and registration/track/form; approve
the exact GitHub destination and refs; approve rights-cleared media hosting;
verify resulting public links; review final values and terms; explicitly approve
Dojo submission/Marketplace publication. Dojo's historical public copy says delivery
also publishes the Marketplace listing, so final approval must cover both.
No production deployment is needed for the proposed recorded/local-run delivery,
subject to the active form accepting it.
