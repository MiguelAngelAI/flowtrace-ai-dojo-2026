# T09 submission copy and publication checklist

Prepared locally on November 21, 2026, America/Costa_Rica. No form was saved,
registration created, asset uploaded or submission sent. Product claims below
refer to the tested T07 application, `ed232255f09da83f684c8803f4bb862816e4443a`,
and the T08 presentation commit `cb9c28a64824b330e2a2e1abd60f39e67145221e`.

## What was actually verified about Dojo

The supplied [event page](https://www.trydojo.io/hackathons/dojo-ai-hack) is also
listed in the official [hackathon sitemap](https://www.trydojo.io/sitemap-hackathons.xml).
Its public HTML and Event JSON-LD specify the start as November 20 at 09:00 CST
and the end as **November 22, 2026 at 23:59 Costa Rica**, equivalent to
`2026-11-23T05:59:00Z`. This corroborates the user's deadline. The same page lists
registration closing November 20 at 23:59 CST, teams of 1–4, two prize tracks,
and automatic Marketplace publication on delivery. The owner's actual
registration, team/captain status and eligible track still need confirmation.
Do not infer them from a public account or an existing GitHub repository.

The [second supplied URL](https://www.trydojo.io/hackathons/dojo-ai-hack?event=dojo-ai-hack&returnTo=%2Fevents)
selects the same event with return-navigation parameters. Neither URL is a
submission receipt.

**Exact active form: NOT VERIFIED.** Browser access failed; the native fallback
then stopped because the current browser URL could not be established safely.
No further UI interaction was attempted. Public read-only HTTP retrieval did
work. The official frontend exposes a submit route at
`/hackathons/dojo-ai-hack/submit`, but that authenticated route was not opened in
a working browser session. Its event-specific field configuration, custom
questions, final legal acknowledgments and the user's registration are unknown.

The following evidence is stronger than a guessed checklist but narrower than
an observed authenticated form:

- The deployed public form component and English localization identify the
  built-in labels below, a 500-character description limit and supported media.
- The public save handler requires description, logo and banner **when those
  built-ins are enabled**. Default name is required; a custom title question can
  replace it. Final submission requires a selected track when the event has
  tracks and retains that built-in.
- The event may hide built-ins and define its own required questions. Therefore
  the default form is not proof that every listed field is required for this
  particular event. Confirm the active form before sending anything.
- Public copy indicates the submitted project is listed free under the team's
  name and controlled by its captain. Treat the final action as both hackathon
  submission and Marketplace publication, not a private draft save.

Sources inspected through public GETs, release marker `dojo-os@1.51.0`:
[form component](https://www.trydojo.io/assets/ParticipantProjectSubmissionForm-D-qXqTwT.js),
[save/submit validation](https://www.trydojo.io/assets/SubmissionDeadlineBanner-D1Gk2USV.js),
[event configuration binding](https://www.trydojo.io/assets/HackathonSubmitPage-CT1l0ju-.js),
[built-in field schema](https://www.trydojo.io/assets/hackathonSubmissionForm-DRWNddCN.js),
[English labels](https://www.trydojo.io/locales/en/hackathons.json).
Asset filenames are deployment-specific; their retrieval hashes and the public
event response are preserved in ignored `artifacts/t09/submission/`.

## Proposed values for the known built-in form

These are prepared values, not submitted values. Requiredness is from public
frontend code; event-specific overrides remain unverified.

| Exact English label / key | Observed default rule | Proposed value or action |
|---|---|---|
| Name / `name` | Required in default form; may come from team/custom title | `FlowTrace AI` (working title; owner to approve final name) |
| Select Track / `track_ids` | Required for final submission if tracks exist and field is retained | Owner must choose an actual eligible track; names/eligibility not verified |
| Platform Type / `platform_type` | No required gate found in inspected default save code | `Web` (`web`); local web workspace with Python backend and stdio MCP adapter |
| Project Description / `description` | Required when enabled; at most 500 characters | The 452-character description below |
| Upload logo / `logo` | Required by save handler when enabled; PNG/JPEG/WebP/SVG, at most 5 MiB | MISSING: prepare/select an approved original logo if the active form requires it |
| Upload banner / `banner` | Required by save handler when enabled; PNG/JPEG/WebP/SVG, at most 10 MiB | MISSING as a dedicated asset: select/crop an authentic existing screenshot if the active form requires it |
| Demo video / `demo_video_url` | Optional in inspected default save code; help requests a 2–3 minute walkthrough | New unlisted YouTube URL after approval/upload; currently missing |
| Pitch deck / `pitch_deck_url` | Optional in inspected default save code | New viewer-accessible Google Slides or accepted deck URL after approval/upload; currently missing |
| Live app / `live_demo_url` | Optional in inspected default save code; described as a deployed app | Leave empty if permitted; use recorded demo plus local-run package. Do not enter localhost or claim a hosted app |
| Technologies / `technologies` | Comma-separated values; no required gate found | `Python, FastAPI, Pydantic, SQLite, OpenAPI, JSON Schema, MCP Python SDK, Next.js, React, TypeScript, Tailwind CSS, React Flow, Pytest, Playwright` |
| GitHub repository / `repo_url` | Public repository selector or manual URL | `https://github.com/MiguelAngelAI/flowtrace-ai-dojo-2026` only after the approved event implementation is published and anonymous access verified; currently it is the planning baseline |
| Social Media Links | X, LinkedIn and Discord inputs; no required gate found | Leave empty unless the owner supplies approved project/profile links |
| What is your project? / `marketplace_category` | Conditional Marketplace card | Recommend `Tool` (`tool`), since the product includes both a workspace and MCP; owner confirms |
| One line for the card / `tagline` | Conditional Marketplace card, at most 90 characters | `Trace it. Understand it. Fix it.` (32 characters) |
| Custom questions / `custom_answers` | Event-defined types and required flags | Unknown until active form is inspected; use the prepared copy below only where appropriate |

No evidence establishes separate active fields named Product features,
Differentiation, AI coding tools or Pre-event work for this event. Those sections
are supplied as adaptable submission text, not invented form requirements.

## Complete English submission text

### 1. Project name

FlowTrace AI

Working title; no trademark clearance or final brand selection is claimed.

### 2. Project description — 452 characters

FlowTrace AI helps developers and IT analysts investigate failed API transactions from imported JSON/JSONL evidence and OpenAPI contracts. A deterministic Python engine reconstructs supported relationships, identifies contract discrepancies and explains what is verified or still unknown. Explore the same revisioned case in a standalone visual workspace or through three MCP tools. The demo executes a failing and corrected three-service sandbox flow.

### 3. One-line tagline

Trace it. Understand it. Fix it.

### 4. Technologies

Python, FastAPI, Pydantic, SQLite, OpenAPI, JSON Schema, official MCP Python SDK,
Next.js, React, TypeScript, Tailwind CSS, React Flow, Pytest and Playwright.
Remotion was used separately for the recorded product video; it is not an
application runtime dependency.

### 5. Product features

- Import bounded JSON/JSONL evidence and supported OpenAPI JSON contracts into
  revisioned local cases, with redaction before persistence.
- Reconstruct transactions using supported identifiers, preserving conflicts and
  insufficient evidence instead of inventing service relationships.
- Explore an interactive transaction graph, keyboard-accessible event list,
  findings, exact source/contract evidence and deterministic Understand It text.
- Use the same case, revision and evidence through REST and three stdio MCP
  tools: `load_investigation`, `investigate_failure` and `get_evidence`.
- Reproduce an actually executed failing and corrected three-service sandbox;
  distinguish schema checks from sandbox integration verification.

### 6. Differentiation

FlowTrace centers the investigation handoff on understanding: the captured
observation, the selected expectation, the discrepancy, supporting locators and
what remains unknown. Its visual workspace and MCP adapter share one
deterministic engine. Missing evidence remains visible, and a corrected payload
is not presented as proof of a production fix. This is a focused workflow for
imported evidence, not a claim of exclusive technology or superior accuracy.

### 7. AI coding tools and methodology

Codex assisted with planning, Python and TypeScript implementation, test design
and execution, review, documentation, Playwright capture and presentation
production. The owner defined scope and approval boundaries. Work proceeded in
bounded tasks on a separate event branch, with actual regression checks,
source/evidence hashes and failed attempts recorded in HACKATHON_PROGRESS.md.
Independent agent reviews supported validation. The product's correctness and
P0 explanations do not require a hosted model or an external AI account.

Task prompts requested GPT-6 Astra, but that request alone is not telemetry
confirming the exact model used in every run. Do not claim independently
verified per-run model identifiers. Do not upload private chats as proof of AI
use; the repository's methodology and executed evidence provide a safer record.

### 8. Target users

Developers, integration engineers, L2/L3 support analysts and QA investigating
failed API transactions from exported evidence. The next validation step is an
independent user investigating a sanitized real case. No customer adoption,
revenue or validated time-saving claim is made.

### 9. Known limitations

Local single-operator P0 preview, tested on Windows with Chromium and the official
Python MCP SDK. JSON/JSONL input and a documented OpenAPI body-schema profile
are supported; arbitrary URLs, live observability connectors and repository
scanning are not. No hosted authentication, multi-user tenancy, remote MCP,
automatic code patching, production request execution or LLM diagnosis is
implemented. Sandbox verification does not prove a production fix. Other
desktop MCP clients and operating systems are unverified. Project distribution
licensing and third-party media rights require final owner review.

### 10. Pre-event work disclosure

Product planning, architecture documents and a separate private T01 prototype
were developed before the event on November 16, 2026. Prior design/prototype
experience informed the event work. That private implementation and history
were not copied, merged or cherry-picked into the competitive repository.
The public starting point is documentation-only commit
`8fd506fccaa617f0dd47f9db4d455c5e695f044d`.
The event baseline was captured late at `2026-11-20T17:44:20.159143-06:00`
and remains marked LATE_CAPTURE. Subsequent event commits and progress records
identify the actual implementation. Keeping the earlier prototype private does
not erase prior work or establish eligibility; the organizer must determine
eligibility under its rules.

## Asset hosting plan — approval required before every external step

| Asset | Existing local source | Proposed destination and verification |
|---|---|---|
| Product video | `artifacts/t08/video/flowtrace-demo.mp4` (164.011 s, 1080p) | Owner's YouTube channel, Unlisted; title `FlowTrace AI — Trace it. Understand it. Fix it.`, description disclosing recorded synthetic sandbox and demonstrated revision. Upload only after narration/license clearance and approval. Verify playback anonymously, audio, captions and 1080p processing; record the actual URL |
| Deck | `artifacts/t08/deck/v5/FlowTrace-T08-Pitch.pptx` and `.pdf` | Import into approved Google account/Slides; inspect all eight slides and notes after conversion, then set Viewer access for anyone with the link if authorized. Verify signed-out access. If fonts/layout shift, use the accepted PDF on an organizer-approved host |
| Source | Reviewed event commit and package | Publish explicit approved Git refs to the existing GitHub repository, preserving baseline/history; verify public SHA, tree and license status. Never use `--all`, `--mirror` or force push |
| Demo | Same local source and recorded evidence | Prefer video plus reproducible local package for this local-auth architecture; do not expose the current service directly to the internet. Leave Live app empty if the actual form permits; otherwise seek an accepted local-run alternative |
| Logo/banner | No dedicated logo/banner delivered; authentic screenshots are available for a possible banner | Confirm enabled fields, then prepare/select and review original assets. Upload only after approval; do not reuse Dojo or third-party brand marks |

YouTube Unlisted is link-accessible and reshareable, not confidential access.
[YouTube visibility documentation](https://support.google.com/youtube/answer/157177?hl=en)
and [Google Drive link-sharing documentation](https://support.google.com/drive/answer/7166529?hl=en)
support the proposed access settings. [Google Slides sharing guidance](https://support.google.com/a/users/answer/9310270?hl=en)
documents viewer roles. These are plans, not uploads or verified hosted links.

## Risk-ordered final checklist

| Priority | Item | Current status / owner action |
|---|---|---|
| P0 | Existing Dojo registration and captain access | UNVERIFIED. Public registration cutoff has passed; owner must confirm existing accepted registration or organizer-permitted access. Do not create another account/team to bypass a gate |
| P0 | Active event form, track and required custom answers | UNVERIFIED. Inspect authenticated form and capture labels/limits before filling; no guessed track or eligibility answer |
| P0 | License and media rights | Resolve the T09 license review before source/media distribution; no public project license selected automatically |
| P0 | Exact GitHub refs/content approval | Review final candidate SHA, history inventory and publication plan; owner approval required before pushing |
| P0 | Video/deck hosting | Local files ready; hosted URLs MISSING. Owner approves destination account, asset version and visibility; verify actual links before entering them |
| P0 | Automatic Marketplace publication | Owner must approve final text, assets, visibility and submission action together; distinguish save/draft from submit |
| P0 | Deadline | Official event end corroborates **Nov 22, 23:59 Costa Rica / Nov 23, 05:59Z**. Target completion by 20:00 local; do not wait for the last minute |
| P1 | Required logo/banner | Default code requires them if enabled; verify active field configuration and upload only reviewed original assets |
| P1 | Human media review | Full human narration listening and five-minute spoken rehearsal remain NOT RUN in T08; check before upload/live presentation |
| P1 | Public access check | Confirm anonymous repository/video/deck visibility and playable media after approved publication; no private filesystem links |
| P1 | Final package smoke | Use actual T09 reproduction results; do not relabel T07/T08 checks as new runs |
| P1 | Submission receipt | NOT SUBMITTED. After a separately authorized submit, record actual timestamp, receipt/status and accessible project/Marketplace URLs |

Optional unless the active form or organizer makes them required: social links,
live hosting, pricing, additional promotional materials and further presentation
polish. Do not add features or infrastructure to fill an unconfirmed requirement.
