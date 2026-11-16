# T05 — Standalone visual investigation workspace

Preparation artifact only; execute only when assigned. Recommended model: GPT-6 Astra; reasoning effort: Medium.

Read [AGENTS.md](../../AGENTS.md), [ROADMAP.md](../ROADMAP.md) T05, [PRD.md](../PRD.md), [ARCHITECTURE.md](../ARCHITECTURE.md), [INVESTIGATION_ENGINE.md](../INVESTIGATION_ENGINE.md), [MVP_SCOPE.md](../MVP_SCOPE.md), [DEMO_SCENARIOS.md](../DEMO_SCENARIOS.md), [HACKATHON_RUNBOOK.md](../HACKATHON_RUNBOOK.md) and [HACKATHON_PROGRESS.md](../../HACKATHON_PROGRESS.md). Verify the actual baseline, authorized separate event worktree and accepted T04/T03 dependencies. If missing, stop; never use private T01 branches as a hidden dependency or modify their files.

Build only the minimal Next.js/TypeScript UI: in-memory local session token input, case creation/upload, operation catalog, transaction chooser, selectable React Flow graph with equivalent keyboard event list, findings, evidence inspector and deterministic Technical explanation. Align DTOs with backend schemas. Render observed/expected evidence, revision, coverage, uncertainty and verification scope honestly. Include empty/loading/partial/error and stale-selection handling. Escape all untrusted text. No diagnosis rules in TypeScript, fabricated demo responses, hosted auth, Test Lab execution or optional P1 views.

Acceptance: D01/D02 import → transaction → graph → finding → correct source/contract evidence works without an AI account or terminal. Unknowns remain visible and missing checks cannot produce a healthy badge. Failed requests/selection changes cannot mislabel old evidence as new. All displayed findings preserve engine provenance; no invented functionality.

Run actual type-check/build and relevant Playwright journeys, including unavailable evidence, failed API calls, hostile labels and keyboard navigation. Record exact commands, results and limitations. If styling costs time, use native controls while preserving functional gates. Do not replace the working UI with screenshots or hardcoded conclusions.

Report changed files, implemented/incomplete features and actual tests; update progress. Review task diff and secrets, stage only named task files and create a **local commit after validation**. Preserve unrelated changes/history. No push, deployment or publication unless separately approved. Failed gates remain incomplete.

**Stop after T05; do not start T06 or any optional feature.**
