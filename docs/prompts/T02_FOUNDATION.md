# T02 — Import to persisted evidence-backed case

Preparation artifact only; do not execute until explicitly assigned. The filename does not renumber T01: this is the roadmap's **T02 persisted intake** task. Recommended model: GPT-6 Astra; reasoning effort: High.

Read [AGENTS.md](../../AGENTS.md), [ROADMAP.md](../ROADMAP.md) T02, [ARCHITECTURE.md](../ARCHITECTURE.md), [INVESTIGATION_ENGINE.md](../INVESTIGATION_ENGINE.md), [MVP_SCOPE.md](../MVP_SCOPE.md), [DEMO_SCENARIOS.md](../DEMO_SCENARIOS.md), [HACKATHON_RUNBOOK.md](../HACKATHON_RUNBOOK.md) and [HACKATHON_PROGRESS.md](../../HACKATHON_PROGRESS.md).

Verify the authorized event worktree, actual baseline and accepted T01 implementation/tests on this branch. A report about the separate pre-event T01 backup does not satisfy this dependency. If T01 is absent or its gate fails, stop and report the blocker; do not copy private code, bootstrap T01 silently or modify the original dirty workspace.

Implement only JSON/JSONL import, documented mapping profile, bounded optional workflow/HTTP-example intake, manifest/service binding and revisioned contract selection, redaction-before-persistence, source hashes/locators, SQLite atomic storage and evidence/catalog retrieval. Add create/import/get/evidence REST routes with local token, Origin/Host and case isolation checks. Use the existing import route's `base_revision`/selection semantics; no arbitrary URLs or external `$ref` resolution. Do not implement T03 correlation, product MCP tools or UI.

Acceptance: accepted/rejected counts and source locators reconcile; partial malformed JSONL retains valid records; identical imports are idempotent; revised data/selection creates an immutable revision; restart retains sanitized data; failed writes leave the old revision intact. Every finding retains observation/expectation provenance. Missing/redacted data is never a fabricated value.

Run actual D07 and intake D10/D12 tests, rollback/restart and duplicate-key tests, bounded/deep input, secret sentinel exclusion, case isolation, invalid contract and stale/invalid selection tests. Record commands, exit codes and limitations. Do not install/run unrelated dependencies or claim tests that were not executed.

Report changed files and implemented versus incomplete behavior; update progress with phase, actual evidence and pre-event disclosure. Review the diff/secrets and stage only named task files. Create a normal **local commit after validation**; no amend/rebase, unrelated staging, push, deployment or publication without separate explicit authorization. Failed gates remain incomplete.

**Stop after T02. Do not begin T03 or another task.**
