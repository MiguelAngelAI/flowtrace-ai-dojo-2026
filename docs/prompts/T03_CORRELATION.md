# T03 — Transaction reasoning and portable graph

Preparation artifact only; execute only when assigned. Recommended model: GPT-6 Astra; reasoning effort: Extra High.

Read [AGENTS.md](../../AGENTS.md), [ROADMAP.md](../ROADMAP.md) T03, [INVESTIGATION_ENGINE.md](../INVESTIGATION_ENGINE.md), [ARCHITECTURE.md](../ARCHITECTURE.md), [MVP_SCOPE.md](../MVP_SCOPE.md), [DEMO_SCENARIOS.md](../DEMO_SCENARIOS.md), [HACKATHON_RUNBOOK.md](../HACKATHON_RUNBOOK.md) and [HACKATHON_PROGRESS.md](../../HACKATHON_PROGRESS.md). Verify the event baseline, selected worktree and passing T02 dependency on this branch. Preserve all unrelated and private pre-event work; if the prerequisite is missing, stop rather than rebuilding it or copying private code.

Implement only transaction selection/catalog, identifier-scoped membership, unique request/response pairing, explicit parent links, clearly labeled candidate inference, applicable contract matching and narrow workflow conditions. Produce stable evidence-backed findings, coverage/unknown/conflict results, normalized actual graph, escaped Mermaid and deterministic Technical explanation. Business logic stays in the shared Python engine. No UI, extra MCP tools, LLM-based conclusions, invented hops or unconditional missing-step claims.

Acceptance: D01–D06/D08–D09 match explicit ground truth; a failed payment does not generate a false missing-Inventory violation. Preserve evidence provenance: every observed node and finding resolves its source evidence and immutable expectation selection. Time proximity is not confirmed causality; ambiguous IDs/routes remain unresolved. Repeated/permuted input yields stable semantics.

Run actual tests for missing/conflicting IDs, environments, retries, skew, ambiguous routes, expectation conflicts, unsupported schemas, graph references, renamed IDs and shuffled input. Record precision/recall only from computed fixture results. Do not consume test oracle files in engine code or invent successful test outcomes.

Report changed files, implemented/incomplete behavior, exact commands/results and remaining limitations. Update the event progress record. Review the diff and secrets, explicitly stage only assigned files and create a **local commit after validation**. Preserve existing history; no unrelated staging, push or deploy/publication without separate explicit approval. If acceptance cannot pass, report incomplete and stop.

**Stop after T03; do not begin T04.**
