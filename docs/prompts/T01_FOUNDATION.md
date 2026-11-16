# T01 — Deterministic foundation on the event branch

Preparation artifact only; do not execute until explicitly assigned. Recommended model: GPT-6 Astra; reasoning effort: High.

Read [AGENTS.md](../../AGENTS.md), [ROADMAP.md](../ROADMAP.md) T01, [PRD.md](../PRD.md), [ARCHITECTURE.md](../ARCHITECTURE.md), [INVESTIGATION_ENGINE.md](../INVESTIGATION_ENGINE.md), [DEMO_SCENARIOS.md](../DEMO_SCENARIOS.md), [HACKATHON_RUNBOOK.md](../HACKATHON_RUNBOOK.md), [HACKATHON_BASELINE_PROCEDURE.md](../HACKATHON_BASELINE_PROCEDURE.md), and [HACKATHON_PROGRESS.md](../../HACKATHON_PROGRESS.md).

Verify the actual event baseline and a separate authorized event worktree derived from reviewed main. Main contains no application. A private T01 prototype already exists before the event; disclose that prior development/design experience and preserve all original refs/worktrees. Do not copy, merge or cherry-pick its implementation. If the branch/baseline prerequisites are absent, stop and report them; do not modify the original dirty workspace.

Implement **only canonical T01** from the published specification: backend packaging, minimal Pydantic event/evidence/finding models, deterministic `analyze_operation`, synthetic contract/payload controls, appropriate dependency locks and official SDK compatibility smoke. Do not build persistence, full REST/MCP product tools, UI or any T02 scope. Preserve evidence provenance through source and schema pointers in every finding; unsupported or unavailable evidence stays explicit.

Acceptance: a complete request missing currency yields a real validator finding; a valid request yields no violation; an uncaptured body yields insufficient evidence. External references are blocked; unsupported assertions cannot claim a pass; rules do not branch on fixture IDs/names. Run real Pytest invalid/valid/unknown/schema/reference tests and the actual SDK smoke, and record exact commands, versions, exit codes and failures. No invented results, dependencies or functionality.

Report implemented versus incomplete behavior and changed files. Update the progress record with real times, phase, prior-work disclosure and evidence. Review the task-specific diff, check for secrets, stage only named task files and create a normal **local commit after validation**. Never stage unrelated files, amend old commits, push, deploy or publish unless separately approved for that action. If acceptance fails, report incomplete and do not claim completion.

**Stop after T01 and its report/validated local commit. Do not start T02.**
