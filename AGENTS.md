# Working on FlowTrace AI

Inspect the branch and working tree before editing. Keep changes on a topic branch,
preserve other people's work and stay within the requested scope. Do not rewrite
history. Push, merge, release, deploy or change licensing only with explicit approval.

## Where to start

Read the [development guide](docs/DEVELOPMENT.md) for setup and tests, then the
relevant section of [architecture](docs/ARCHITECTURE.md) for behavior. For UI
work see [product context](web/PRODUCT.md) and [design](web/DESIGN.md).
Use the [scenario matrix](docs/DEMO_SCENARIOS.md) for expected results.
The hackathon ledger and archive are historical records. Consult them only for
provenance, reproduction or attribution work.

## Invariants

- Keep rules and Pydantic models in `backend/flowtrace/domain/`. The application layer coordinates intake and analysis. FastAPI owns SQLite. The Next.js workspace and stdio MCP adapter consume the same REST results.
- Change canonical models first. Regenerate web types with `npm.cmd --prefix web run schemas` and check parity. Keep the engine deterministic and independent of LLMs, transports and storage.
- Cite evidence for observed nodes and relationships. Shared identifiers or nearby timestamps alone do not prove causality. Preserve ambiguity, missing evidence, conflicting contracts and conditional workflow steps. Never derive answers from fixture names or test oracles.
- Keep schema checks separate from sandbox execution. Neither establishes a production fix.
- Treat imported content as untrusted data. Bound input, redact before persistence, resolve only internal references and escape rendered labels. Enforce token, Host, Origin, case and revision boundaries. Keep MCP on the fixed loopback backend.
- Never execute imported content, fetch arbitrary URLs or expose secrets. Keep credentials, databases, real evidence and environment files out of Git. Use synthetic fixtures, disposable storage and bundled loopback services for tests.

## Before committing

Run [the relevant checks](docs/DEVELOPMENT.md#verification) and report commands,
failures and skips. Cover changed behavior with positive, negative and unavailable
evidence cases. Exercise retries, skew and conflicts for correlation changes,
security tests for input or access changes, real SDK parity for API/MCP changes,
and build plus browser journeys for UI changes.

Update the owning guide when commands, behavior or limits change. Validate links
with `.venv/Scripts/python.exe scripts/check_repository_docs.py`. Keep original
evidence, baseline markers, notices and disclosures intact. Record maintenance
results in the change summary, separate from dated event reports.

Review the staged diff and scan for secrets and private paths. Use a concise
subject such as `fix: preserve conflicting contract selections`. Commit only
verified work within the authorized scope.
