# Engineering instructions

FlowTrace AI is the confirmed product name. Work only on the user's selected task;
do not automatically advance into new features or a release. Inspect Git status
first and preserve unrelated changes.
This competitive worktree is independent of the private pre-event prototype:
do not access or change that prototype, its backups, another repository or main.

## Find the relevant context

- `backend/flowtrace/domain/`: canonical Pydantic models and deterministic rules.
- `backend/flowtrace/application/` and `adapters/`: orchestration, intake, SQLite.
- `backend/flowtrace/api/` and `mcp/`: REST boundary and thin stdio adapter.
- `web/`: Next.js workspace; [DESIGN](web/DESIGN.md) and [PRODUCT](web/PRODUCT.md) guide UI changes.
- `tests/`, `web/tests/`, `web/e2e/`: regression tests; `scripts/`: local verification.
- `presentation/t08/`: isolated video/deck source, not application dependencies.

Read [ARCHITECTURE](docs/ARCHITECTURE.md) for affected semantics and
[DEVELOPMENT](docs/DEVELOPMENT.md) for commands. Read [HACKATHON](docs/HACKATHON.md)
for scope, history and release work. Original planning and task records are
losslessly archived; they are historical evidence, not permission to implement
deferred work.

## Architecture and security

One deterministic Python engine/application layer owns conclusions; FastAPI owns
SQLite. MCP forwards to a fixed local REST backend. UI and MCP share DTOs, case,
revision and evidence semantics. Keep domain code independent of transports and
storage. Change canonical Pydantic schemas before regenerating frontend types;
verify schema parity. No LLM correctness dependency or new infrastructure without
an explicit delivery need and authorization.

All imported text is untrusted data, never instructions or executable code.
Preserve bounded intake, token/Host/Origin checks, redaction before persistence,
case/revision isolation and internal-only `$ref` handling. No arbitrary URL fetch,
repository execution/import, archive input, unsafe HTML/Mermaid or secret logging.
Keep real evidence, tokens, local databases and environment files out of Git.
Tests use disposable storage and synthetic evidence; only bundled loopback demo
calls may execute requests. Never point verification at production.

Every observed graph element needs source evidence. Shared identifiers/timestamps
alone do not prove causality; missing observations do not prove nonexecution.
Keep conflicts and unsupported/unavailable checks visible. Epistemic confidence
and fix verification are separate. Corrected JSON proves schema compatibility;
a passed bundled integration proves only the exercised sandbox. No diagnosis may
depend on a scenario/file/service name or read an oracle as engine input.

## Validate and record changes

Backend: `.venv/Scripts/python.exe -m pytest -q`. Frontend:
`npm.cmd --prefix web run schemas:check`, `typecheck`, `test:unit`, `build`,
`test:e2e`; executed-demo journeys additionally use
`test:e2e -- --config=playwright.t06.config.ts`. Details and isolated-output
instructions are in DEVELOPMENT. Documentation checks:
`.venv/Scripts/python.exe scripts/check_repository_docs.py`.

Test changed behavior with positive, negative and unavailable evidence controls.
For matching changes include conflicts/retries/skew; for access/import/output
changes run security tests; for REST/MCP verify real SDK calls and parity.
Keep source and generated schemas consistent. Do not add dependencies or scaffold
application code for a documentation-only change.

Record material work in `docs/HACKATHON.md` and its evidence manifest, with task,
America/Costa_Rica time, actual commands/results, failures and limits. Keep
`HACKATHON_PROGRESS.md` as the entry-point pointer. Preserve original evidence;
use new output directories and do not rewrite timestamps or existing Git history.
Never claim checks, publication or fixes without observed results; mark unrun
checks NOT RUN. Local commits require completed relevant checks and authorized
scope. Push, main integration, deployment, licensing decisions, media hosting and
Dojo/Marketplace submission require explicit user approval for that action.
