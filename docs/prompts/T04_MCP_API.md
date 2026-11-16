# T04 — Shared REST and MCP investigation

Preparation artifact only; execute only when assigned. Recommended model: GPT-6 Astra; reasoning effort: High.

Read [AGENTS.md](../../AGENTS.md), [ROADMAP.md](../ROADMAP.md) T04, [ARCHITECTURE.md](../ARCHITECTURE.md), [INVESTIGATION_ENGINE.md](../INVESTIGATION_ENGINE.md), [MVP_SCOPE.md](../MVP_SCOPE.md), [DEMO_SCENARIOS.md](../DEMO_SCENARIOS.md), [HACKATHON_RUNBOOK.md](../HACKATHON_RUNBOOK.md) and [HACKATHON_PROGRESS.md](../../HACKATHON_PROGRESS.md). Verify the actual event baseline, separate authorized worktree, accepted T03 and T01 SDK smoke on this branch. Missing prerequisites are blockers; do not import private T01 code or modify its worktrees.

Complete the specified REST v1 routes/envelopes/pagination and the official-SDK stdio adapter with exactly `load_investigation`, `investigate_failure` and `get_evidence`. The adapter forwards to a fixed local backend; it owns no SQLite writer or duplicate business logic. Bundles are allowlisted IDs, never paths/URLs. Preserve case/revision IDs, source locators, finding facts, graph uncertainty and coverage in structured results. Publish/test generated input/output schemas for the pinned SDK major version. No remote MCP, execution tool, UI or hosted LLM integration.

Acceptance: a real spawned SDK client discovers/calls all tools; results match REST for the same revision and evidence IDs, preserving evidence provenance across transports. Bad input, token failure, unknown/cross-case IDs, stale cursors and backend-down states produce explicit sanitized outcomes. Stdout remains protocol-only. An available desktop-client smoke is recorded accurately; do not claim untested universal compatibility.

Run actual transport/schema/parity tests, error/pagination/auth tests, malicious bundle/path input and stdout purity tests. Record exact command/results, SDK/client versions and not-run limitations. No fabricated output or live credentials in documentation.

Report changed files and implemented/incomplete behavior; update progress with actual evidence. Inspect the diff for unrelated changes/secrets, explicitly stage only task files and create a **local commit after validation**. Do not amend/rewrite old history, push or deploy/publish unless separately approved for that action. Failed gates remain incomplete.

**Stop after T04; do not start T05.**
