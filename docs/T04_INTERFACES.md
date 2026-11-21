# T04 shared REST and MCP investigation

The competitive branch exposes the existing T01/T02/T03 application services. MCP is a thin official Python SDK 2.3.0 stdio adapter: it imports transport/domain schemas, not SQLite, bundles or analysis services. Only the fixed backend writes SQLite and runs the engine. No frontend, hosted LLM, remote MCP or API execution is included.

## Local configuration

Use the existing Python 3.12 environment and unchanged hash lock. In PowerShell, from the competitive worktree:

```powershell
$env:FLOWTRACE_LOCAL_TOKEN = (.venv/Scripts/python.exe -c 'import secrets; print(secrets.token_urlsafe(32))')
$env:FLOWTRACE_BACKEND_URL = 'http://127.0.0.1:8000'
.venv/Scripts/python.exe -m flowtrace.api.app
```

Start the MCP subprocess in a second process with the **same** token supplied privately through its environment:

```powershell
.venv/Scripts/python.exe -m flowtrace.mcp.server
```

An SDK/desktop host launches that command with args `-m flowtrace.mcp.server` and the two environment variables. Configure the executable's absolute path locally if the host does not use this working directory. Keep that host configuration and token outside Git; do not put credentials in command-line arguments, URLs, screenshots or documentation. Generating a different token for the second process will correctly fail authentication. The adapter requires explicit configuration; it does not discover tokens or destinations.

The only accepted backend origin is exactly `http://127.0.0.1:8000`. Alternate hosts, ports, schemes and paths fail startup. Proxies and redirects are disabled; each HTTP operation has a 10-second timeout and a 32 MiB response cap. Invalid/unavailable backend replies become sanitized `BACKEND_UNAVAILABLE` envelopes. Stdout belongs exclusively to the SDK protocol; startup/SDK diagnostics use stderr. The backend retains exact Host/Origin checks, token comparison, sanitized persistence and upload bounds from T02. DELETE is added to the trusted-origin preflight allowlist, while all data/mutation requests still require authorization.

## REST v1

Existing create/import/get/evidence/operations routes remain. Added:

| Route | Request/result |
|---|---|
| `GET /api/v1/investigations/{id}/transactions` | Required revision; optional cursor/limit; transaction selectors and ambiguity summaries |
| `POST /api/v1/investigations/{id}/analyses` | JSON revision, selector and optional config; canonical T03 AnalysisResult |
| `POST /api/v1/bundles/{bundle_id}/load` | Only `foundation-demo`; idempotent synthetic case plus initial catalogs |
| `DELETE /api/v1/investigations/{id}` | Explicit authenticated whole-case deletion; other cases remain untouched |

Case GET now includes the first page of both catalogs, each limited to 50 entries. Catalog endpoints default to 50 and allow at most 200. Every cursor is signed with the local token and binds case, exact revision, catalog kind and offset. Wrong revision/case/kind, tampering and token rotation invalidate it explicitly. A cursor for an older immutable revision remains usable **only with that exact old revision**; it is not silently relabeled current. Transaction summary includes unassigned/excluded-example counts. The underlying bounded T03 catalog computes its entries before paging; no performance claim is made here.

Success and domain-error responses use `Envelope` from `domain/transport.py`: schema_version, request_id, applicable case/revision, data and error. Request IDs intentionally differ between separate REST and MCP calls. Semantic parity compares `data` and scope IDs, not newly generated request IDs. Analyses remain deterministic read-only computations; there is no separate transport-specific cache or engine.

The fixed bundle contains one deliberately incomplete synthetic request and one contract. It is not a T06 executed-service demo. Its source preparation, case, revisions and durable bundle mapping commit in one SQLite transaction; failures leave no orphan case. Concurrent writers use the existing short busy timeout. Repeated loads and process restart preserve the mapping. No user-supplied file path/URL can select bundle content. After explicit deletion, loading the ID creates a new case. Bundle aliases/custom registry loading are not exposed.

Whole-case deletion is the explicit exception to revision retention: inside one writer transaction the revision-delete guard is temporarily removed, that case's revisions and bundle mapping are removed, and the guard is restored before commit. Rollback restores transactional DDL as well. Ordinary revision deletion/update remains prohibited, including for other cases. This is logical deletion, not forensic secure erasure of SQLite/OS backups.

## Exactly three MCP tools

Each tool accepts a typed `request` object; tool input/output schemas were obtained from actual SDK discovery and are recorded in [generated schemas](evidence/T04_SCHEMAS.json).

- `load_investigation`: exactly one of bundle_id or investigation_id. An existing case may specify revision; catalog is transactions/operations, with optional limit/cursor. Catalog access requires an exact revision; a cursor requires catalog/revision. Bundles cannot carry catalog/revision/cursor. The exclusive source rule is expressed in the generated schema and validated at runtime.
- `investigate_failure`: investigation_id, exact revision, selector and optional correlation config. It forwards to the analysis REST route without computing findings.
- `get_evidence`: investigation_id, exact revision and 1–50 evidence_ids. It forwards to scoped sanitized retrieval.

For example, call `load_investigation` with `{"request":{"bundle_id":"foundation-demo"}}`. Use the returned case ID, revision and transaction selector in `investigate_failure`. Use its evidence IDs in `get_evidence`; do not substitute a bare ID from another case or revision.

SDK structural-validation failures are tool errors (`is_error=true`). Backend domain failures preserve the structured envelope's `error` code and no case data, including FORBIDDEN/NOT_FOUND/INVALID_INPUT. Clients must check `error` even when the SDK transport call itself succeeded. Backend unavailability also returns a structured error. No exception details, tokens or raw upload bytes are returned. The shared envelope permits JSON data; the separately exported canonical AnalysisResult schema validates the full analysis body.

The pinned SDK validates nested Python objects strictly, so wire DTO validators convert JSON arrays to tuples only for evidence IDs and candidate-rule arrays. Other types remain strict; the engine's canonical DTOs are unchanged. This fixes the actual SDK interoperability failure observed during testing.

## Executed verification

Started from clean accepted T03 `b5831962a5fe5f57ad6d7344b074e70f7537ee6f`; all 253 prior tests passed before changes. Actual event timestamps, final suite counts and file hashes are in [verification evidence](evidence/T04_VERIFICATION.json). Local raw artifacts are ignored under `artifacts/t04/`.

Commands executed from the competitive worktree:

```powershell
.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t04/gate.xml
.venv/Scripts/python.exe -m pytest tests/test_interfaces.py -q --junitxml=artifacts/t04/first.xml
.venv/Scripts/python.exe -m pytest tests/test_interfaces.py -q --junitxml=artifacts/t04/second.xml
.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t04/final.xml
.venv/Scripts/python.exe -m pip check
.venv/Scripts/python.exe -m pip wheel --no-deps --no-build-isolation --wheel-dir artifacts/t04/wheels .
.venv/Scripts/python.exe -m venv .venv-t04-verify
.venv-t04-verify/Scripts/python.exe -m pip install --no-index --find-links artifacts/t02/wheels --require-hashes -r requirements-win-py312.lock
.venv-t04-verify/Scripts/python.exe -m pip install --no-index --no-deps artifacts/t04/wheels/flowtrace_ai-0.1.0-py3-none-any.whl
.venv-t04-verify/Scripts/python.exe -m pip check
.venv-t04-verify/Scripts/python.exe -m pytest -q --junitxml=artifacts/t04/fresh.xml
```

The first interface run failed one actual MCP evidence call because SDK strict Python validation rejected its list for a tuple field (16 passed/1 failed). The wire-boundary fix then passed all 17 initial interface tests. Two additional rollback/deletion tests brought the final suite to **272 unique tests: 253 previous plus 19 T04 tests**. The full development run passed 272 with zero failures/errors/skips. Fresh-wheel results are recorded separately; repetitions are not additional unique tests.

The live integration test starts a temporary SQLite-backed Uvicorn process at the fixed loopback origin, refuses an occupied port and spawns the **actual official MCP Client** against `python -m flowtrace.mcp.server`. It asserts exactly three discovered tools, generated schema validity, all three successful calls, complete analysis-body schema validation, REST/MCP equality for case/catalog/analysis/evidence, six resolvable evidence references, wrong-token rejection, cross-case/unknown/cross-revision evidence rejection, malformed input, invalid cursors and backend termination handling. A separate raw subprocess checks that every emitted stdout line is JSON-RPC and excludes the synthetic token. Processes are terminated in finally blocks; no existing service is replaced.

Other tests cover malicious paths/URLs as bundle IDs, exclusive request schemas, fixed destination rejection, revision/catalog/tampered cursors, bundle restart/idempotency/atomic rollback, unauthorized deletion, case isolation and restored immutable revision guards. All previous redaction, graph, persistence, contract and SDK smoke tests remain included.

Verified compatibility: Python 3.12.6, official MCP SDK/client 2.3.0, protocol `2026-07-28`, FastAPI 0.165.0 and the existing locked environment. No dependency version or lock changed. Tests intentionally permit only the fixed local integration server through the existing SDK-test exception; other engine tests retain their network-denial fixture.

Desktop-client smoke: **NOT RUN**; no desktop host was configured or claimed compatible. Universal client compatibility is not asserted. Also NOT RUN: browser/UI journey, performance benchmark, T06 service execution, full MVP release gate, remote MCP, deployment/publication/submission. Analysis results are recomputed, not persisted as a new cache. The default synthetic bundle is intentionally small. No privileged request execution is added.

T04's interface gate enables T05 after separate authorization. No T05 implementation was started. Original/private pre-event work and its disclosure remain unchanged; no private prototype was accessed or imported. Main is untouched and no history is rewritten.
