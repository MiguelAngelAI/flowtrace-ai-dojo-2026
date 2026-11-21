# T02 verification record

Status: **completed / PASS for canonical T02**, not full MVP acceptance. Phase: event. Implementation snapshot recorded at `2026-11-20T18:22:42.844709-06:00`; verified record prepared at `2026-11-20T18:38:46.242616-06:00`, America/Costa_Rica. Actual timestamps were not backdated. The original Day 1 baseline remains LATE_CAPTURE. The previously disclosed unsynchronized Windows time-service limitation is not resolved by these tests.

Work stayed on `codex/event-20261120`, in `artifacts/event-20261120` relative to the independent clean repository. Starting HEAD was exactly accepted T01 `9d96f933b653564de7c082d5958b0c5c5c5cbb13`, with a clean tree and three public/event ancestry commits. Main remained `8fd506fccaa617f0dd47f9db4d455c5e695f044d`; no remote was configured. The separate November 16 pre-event prototype remains disclosed; its files, implementation, history and environments were not accessed/imported/copied/merged/cherry-picked. AI assistance was used for implementation, review and test execution; assertions below come from executed checks, not generated success messages.

## Implemented and tested

See [intake protocol, mapping and boundaries](T02_INTAKE.md) and the [machine-readable result/code manifest](evidence/T02_VERIFICATION.json).

| Gate | Executed evidence |
|---|---|
| Accepted T01 prerequisite | 105 existing tests passed before implementation, including real SDK subprocess compatibility |
| D07 | JSON/JSONL intake; valid/malformed/valid lines retain exactly two records and rejected line 2; missing/invalid timestamps; duplicate-key rejection; exact original locators; idempotent replay |
| Immutable revisions | Changed inputs and contract choices create new snapshots; old metadata/events/choices remain queryable; SQLite triggers reject updating old rows |
| Restart | An independently launched Python process opened the same temporary SQLite file and asserted revisions 1/2 and normalized events; a newly created ASGI app retrieved identical prior evidence |
| Atomicity | Injected a failure after actual snapshot INSERT/current-revision UPDATE; rollback left the prior database bytes/revision intact and revision 2 absent; real SQLite writer lock returned BUSY without losing state |
| Contract provenance | Raw/sanitized digests checked; internal references retained original component-schema pointers; catalog coverage marks unsupported assertions |
| T01 compatibility | Persisted invalid/valid/unavailable/null/absent controls preserve outcomes; every generated finding reference resolves through the same-case/revision persisted evidence service; records in one source have distinct analysis IDs |
| Selection semantics | Incoming upload selection, automatic/unresolved/explicit choices, retained explicit choices, selection-only replay, stale base, invalid binding/reference and actual cross-case source rejection |
| D10 intake | Missing/wrong token, hostile Host/Origin, filename traversal, URL/unsupported manifest fields, unsafe/unused external references, encoding/size/depth/count bounds, case/revision evidence isolation |
| Redaction before write | Synthetic sentinel checks at the SQLite write boundary, serialized replies and all database directory files; body captures become unavailable; configured pointers/query secrets and contract examples covered; schema assertions cannot be silently redacted |
| Multipart | Actual ASGI multipart handling, >1 MiB secret-bearing file with disk-spool creation forbidden, duplicate/undeclared/excess file rejection, chunked input limit without Content-Length |
| D12 intake | Hostile instructions/HTML remain inert JSON evidence; forged verification fields are rejected; redacted required values yield insufficient evidence, never a fabricated missing-field finding or verified fix |
| Retrieval | REST create/import/get/evidence parity with application service; signed catalog pagination rejects changed case/revision and invalid cursor; envelope JSON Schema assertions |
| Optional bounded intake | HTTP examples remain examples; workflow declarations accepted without execution, cyclic declarations rejected |

## Commands and observed results

Commands ran from the competitive worktree. `artifacts/t02/` is ignored local run evidence, not a public artifact link. JUnit's suite times differ slightly from Pytest wall-time summaries; the JSON record retains exact JUnit values.

| Command | Result |
|---|---|
| `.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t02/t01-gate.xml` | Exit 0; 105 passed; 4.25 s console |
| `.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t02/first.xml` | Exit 0; 165 passed |
| `.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t02/review.xml` | Exit 0; 182 passed |
| `.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t02/final.xml` | Exit 1; 194 passed, one failed test-helper invocation (duplicate service keyword); corrected without weakening the acceptance assertion |
| `.venv/Scripts/python.exe -m pytest -q --junitxml=artifacts/t02/accepted.xml` | Exit 0; **195 passed**, zero failed/errors/skipped; 18.77 s console |
| `.venv/Scripts/python.exe -m pip download --only-binary=:all: --no-deps --dest artifacts/t02/wheels -r artifacts/t02/resolved.txt` | Exit 0; 48 dependency wheels, hashes recorded in lock |
| `.venv/Scripts/python.exe -m pip wheel --no-deps --no-build-isolation --wheel-dir artifacts/t02/wheels .` | Exit 0; built actual project wheel |
| `.venv/Scripts/python.exe -m venv .venv-t02-verify` | Exit 0; created a new isolated verification environment |
| `.venv-t02-verify/Scripts/python.exe -m pip install --no-index --find-links artifacts/t02/wheels --require-hashes -r requirements-win-py312.lock` | Exit 0; fresh offline hash-verified dependency installation |
| `.venv-t02-verify/Scripts/python.exe -m pip install --no-index --no-deps artifacts/t02/wheels/flowtrace_ai-0.1.0-py3-none-any.whl` | Exit 0; installed non-editable wheel; final rebuilt wheel subsequently installed with `--force-reinstall` after a source-metadata correction |
| `.venv-t02-verify/Scripts/python.exe -m pytest -q --junitxml=artifacts/t02/fresh.xml` | Exit 0; **195 passed**, zero failed/errors/skipped; 16.85 s console |
| `.venv/Scripts/python.exe -m pip check` and `.venv-t02-verify/Scripts/python.exe -m pip check` | Both exit 0; no broken requirements |
| `.venv/Scripts/python.exe scripts/mcp_smoke.py` | Exit 0; official MCP 2.3.0, stdio subprocess, protocol 2026-07-28, discovery/schema/41-to-42 call/invalid-input rejection passed |

There are **195 unique tests**, including the original 105 and 90 T02 additions. Repeated environment runs are not additional unique tests. Invalid-input rejection emits the SDK's expected diagnostic on stderr; it is not a smoke failure. API tests execute the real ASGI application directly without sockets, mocked route results or an external server. Offline tests retain the socket/network-denial fixture; the existing SDK subprocess smoke has its documented Windows event-loop exception.

Dependency changes: added FastAPI **0.165.0** and annotated-doc **0.0.7**. Promoted already installed/tested Starlette **1.10.0**, python-multipart **0.0.34** and Uvicorn **0.54.0** to direct pinned runtime dependencies. The other 46 locked package versions/hashes remain unchanged. Python **3.12.6**, Pydantic **2.14.4**, Pytest **9.2.0**, AnyIO **4.16.0** and official MCP **2.3.0** remain compatible in the actual runs. Lock is Windows x64/CPython 3.12-specific. No frontend dependencies were installed.

Dependency/API review consulted the official [FastAPI upload guide](https://fastapi.tiangolo.com/tutorial/request-files/) and [testing guide](https://fastapi.tiangolo.com/tutorial/testing/), PyPI package metadata, and installed Starlette parser sources. The memory-only multipart guard specifically prevents the normal uploaded-file spool from writing raw evidence before redaction.

## Review fixes and limitations

Review tightened constraint-versus-annotation redaction (including schema properties named example/default), preserved source metadata on duplicate imports, handled huge JSON integer parsing safely, and included the record's root evidence reference in T01 IDs to prevent two records in one file sharing an analysis identity. Final suites cover those changes. The one failed test attempt above was a fixture helper error, not an application acceptance pass; the corrected check executed in both final suites.

Known limits: one documented mapping profile; no arbitrary log-envelope/alias mapping; header/query parameter checking and full OpenAPI semantics remain unsupported; redacted captures are conservatively unknown as a whole. Redaction is a specified key/pattern/pointer policy, not universal secret or PII detection. Snapshots duplicate historical data and have no retention/delete feature. SQLite state is sanitized but not encrypted; no forensic secure-erasure claim. Runtime metadata/case IDs use actual clock/randomness; semantic event/evidence identities are deterministic within their declared scope.

NOT RUN: an external HTTP-listener/browser journey, UI build, product MCP tool sequence/desktop host, transaction correlation, three-service integration execution, performance benchmark, full D01â€“D12 release matrix, deployment or publication. The MCP smoke tests SDK compatibility only. These are later tasks, not substituted by T02's ASGI tests.

T03 readiness: T02's dependency gate passes. The next separately authorized task can consume persisted typed events, immutable selections, workflow declarations, operation catalog and scoped evidence through the application service. It must implement its own correlation/graph gates. No T03 functionality or automatic next-task work was started. The reviewed local commit containing this record is reported after commit; no history is rewritten.

Precommit review: 22 named task files, 48 local Markdown references checked, 13 implementation/config/test hashes verified against the executed-code manifest, fresh import confirmed from the installed wheel, and `git diff --check` passed. Heuristic credential/personal-path scan found no matches in the changed files; this complements the executed sentinel tests and is not universal secret detection. The exact file inventory is in the machine-readable record. Main and the accepted T01 ancestry remained unchanged before the normal event-branch commit.
