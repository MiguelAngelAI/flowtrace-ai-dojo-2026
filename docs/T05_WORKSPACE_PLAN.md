# T05 workspace implementation plan

Goal: complete the canonical [T05](prompts/T05_VISUAL_WORKSPACE.md) in the existing event worktree. The user has authorized the stack, scope, visual direction, tests and local commit. No additional design approval or deployment is required.

## Design and boundaries

A single case workspace serves developers and IT analysts. A narrow context rail holds transactions and the operation catalog. The main area leads with the selected transaction and observed graph; findings sit beside a persistent Understand It explanation. A source inspector opens exact observation or expectation references. Create/import controls precede investigation. Smaller screens stack these areas in reading order. System sans text and monospace values avoid remote font requests. Deep blue-gray surfaces, blue selection, amber unknowns and coral failures provide restrained semantic contrast. No decorative metrics or animation.

The pinned direction is the user's "Professional SaaS dashboard", "Dark-first aesthetic" and specified graph/findings/evidence/Understand It workflow (seed: none, pinned). Guidance from Impeccable and ui-ux-pro-max applies within these constraints. build-dashboard's metrics/publishing workflow does not fit this repository task; stop-slop applies to UI copy, not visual auditing. Existing PRD is authoritative; no parallel design-system project.

## Implementation and checks

- [x] Generate TypeScript domain DTOs from live Pydantic JSON Schema. Keep transport-only projections explicit. Add request identity and cancellation tests before implementing the client. Validate no arbitrary destination, stale response adoption or credential storage.
- [x] Implement memory session, create/open case, typed bounded multipart imports with declared service/environment/version, source diagnostics, contract selections and paginated catalogs. Tests use real temporary SQLite and REST.
- [x] Map the supplied graph to React Flow without adding nodes/relationships. Provide event/relationship lists, findings, workflow/coverage and exact evidence inspector. Render engine explanation and untrusted data as text.
- [x] Execute D01/D02 and unknown/error/stale/hostile/keyboard Playwright journeys against the running production build. Save genuine screenshots, reports and browser details. Test token clearance, delayed evidence after context change, revision conflicts, pagination and missing references.
- [x] Run type-check/build, schema regeneration check and all backend regressions. Review accessibility/contrast/responsive render; make one focused refinement pass and rerun affected checks.
- [x] Review diff and secrets, record actual results/limitations and pre-event disclosure, stage named files and commit locally. Stop before T06.

## Review focus

Delayed responses must not cross case/revision/transaction boundaries. Partial JSONL must retain diagnostics. Failed imports must not suggest a new accepted revision. Empty supported-check results must not imply health. Evidence labels must distinguish observed source from contract/workflow expectation. No client can promote fix verification.

## Baseline

Clean event HEAD cdd71b5c37e836c1b9dda0d621479675974a4221; main unchanged. Actual start 2026-11-21T16:58:32.0606774-06:00. Before edits: 272 tests passed in 55.75 seconds. Private pre-event prototype was not accessed.
