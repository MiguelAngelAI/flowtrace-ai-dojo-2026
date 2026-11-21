# T01 deterministic foundation: setup and verification

Status: **completed on the competitive event branch**, limited to canonical T01. No T02 work, product API, product MCP tools, UI, persistence or integration-service execution is included.

Task started: `2026-11-20T17:52:39.554895-06:00`. Verification record prepared: `2026-11-20T18:08:17.152917-06:00` (America/Costa_Rica, UTC-06:00). Starting event revision: `8d1b0c5f3f8932eb45b4f61a8bfc93e64fc07526`. The captured competitive main remains `8fd506fccaa617f0dd47f9db4d455c5e695f044d`; its [late-capture record](EVENT_BASELINE_20261120.md) is unchanged. The implementation revision is the normal local commit containing this document; the final report identifies its SHA.

A separate private T01 prototype was developed before the event on November 16. Prior design/prototype knowledge is disclosed. This implementation was built from the published specifications inside the competitive worktree; the private prototype, code, locks, environments and history were not accessed, copied, merged or cherry-picked. Main was not modified. No push, deployment, merge or publication is part of this task.

## Reproduce on Windows x64 / Python 3.12.6

From this event worktree (or a future authorized copy of this revision), use a fresh environment path. Preserve any existing environment instead of overwriting it.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip --isolated --disable-pip-version-check install --require-hashes --only-binary=:all: -r requirements-win-py312.lock
.\.venv\Scripts\python.exe -m pip --isolated --disable-pip-version-check install --no-deps --no-build-isolation -e .
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe scripts/mcp_smoke.py
.\.venv\Scripts\python.exe scripts/t01_demo.py
```

The lock includes exact versions and SHA-256 hashes for all 46 resolved dependency wheels, including the build backend and test SDK. It is intentionally platform-specific; other operating systems/interpreters require a separately reviewed lock, not removal of hash checks. The two environments used here had pip 24.2 from the Python 3.12.6 bootstrap. No private pre-event environment was reused.

A wheel was also built with `python -m pip wheel --no-deps --no-build-isolation . --wheel-dir artifacts/t01/wheels`. A second fresh `.venv-verify` installed the locked dependency wheels with `--no-index --find-links artifacts/t01/wheels --require-hashes --only-binary=:all:`, then installed the project wheel with `--no-index --no-deps`. All tests passed against the installed wheel, not an editable source import. The local wheelhouse is ignored and is not part of the tracked source.

## Implemented boundary

- A packaged Python foundation with strict Pydantic DTOs for captures, minimal canonical events, evidence references, findings, coverage and a single-operation result.
- `JsonDocument` holds bounded UTF-8 JSON bytes supplied by the caller. It computes the exact source-byte SHA-256, rejects duplicate keys, non-finite numbers, invalid encodings and structural limits, and returns fresh decoded values. There is no URL/path loader or persistence API.
- `analyze_operation(observation, selected_contract)` is deterministic and performs no network, filesystem, clock or LLM operation. Case/revision guards and explicit service/environment bindings prevent applying an unrelated source. It matches an exact path before templates and reports missing/ambiguous expectations as unknown.
- OpenAPI 3.0.x and 3.1.x document validation uses `openapi-spec-validator`; payload validation uses the corresponding `openapi-schema-validator` dialect. Request/response direction is explicit; OAS 3.1 uses a tested directional policy consistent with the OAS 3.0 read/write validators. Strings are never coerced into numeric body values.
- Internal JSON-pointer references expand within explicit cycle/depth/node limits. External file/HTTP/relative references are rejected before validators run, including unused reference-bearing components. Literal example/enum data is not a reference. Validators receive no network/file resolver handlers; accepted payload schemas are reference-free and use a registry with retrieval disabled.
- Actual constraint violations include body-relative instance pointers, original-document schema pointers (including through internal references), stable IDs and both observation/expectation evidence. Evidence resolution checks source identity, case, revision, full-byte digest and canonical excerpt digest.
- Complete invalid, complete valid, unavailable and explicitly absent-on-wire captures remain distinct. JSON null is preserved as a captured value. The generated capture schema also enforces missing-versus-null rules. Partial/redacted/truncated bodies cannot produce a false successful check.
- Unsupported constraints are explicit coverage outcomes. Response selection follows exact status, class wildcard, then default. A covered non-2xx response is not inherently a violation.
- Results include source references and safe assertions, not raw payload values or library error messages. Fix verification remains `not_tested`; schema compatibility is not an executed correction.

The supported JSON body profile is `type`, `properties`, `required`, `items`, `enum`, `minimum`, `maximum`, `minLength`, `maxLength`, `additionalProperties`, internal references, dialect-specific nullability and directional `readOnly`/`writeOnly`. Metadata does not require a field or replace its captured value. Unknown assertion keywords, format/pattern/compositions/conditionals and boolean schemas are not silently ignored.

## Acceptance evidence

| Gate | Actual result |
|---|---|
| Complete missing-currency control | `issues_detected`, one `REQ_REQUIRED_FIELD`, instance `/currency`, original schema `/components/schemas/Payment/required/2` |
| Complete valid control | `no_issues_in_supported_checks`, zero violations |
| Uncaptured-body control | `insufficient_evidence`, no invented missing-field violation |
| Provenance | Every primary-control reference resolves against the supplied source bytes; tampered source/locator/revision rejected |
| Generic rules | Renamed source/service identities and an unrelated postal-code constraint exercise the same algorithm |
| Dialects and direction | Paired valid/invalid 3.0/3.1 constraints, nullability and readOnly/writeOnly controls pass |
| Unsupported/reference boundaries | Unsupported checks cannot pass; external references, cycles and expansion limits rejected with no network attempts |
| Models | DTO JSON Schema validation and model serialization round trips pass; missing and null differ |
| Official SDK | MCP 2.3.0, actual stdio subprocess, schema discovery, typed round trip and invalid-input rejection pass; negotiated protocol `2026-07-28` |
| Reproducibility | Hash-locked offline install plus project wheel in a fresh environment reproduces all tests |

Development suite: **105 passed, 0 failed, 0 errors, 0 skipped**, 4.17 seconds reported by Pytest. Fresh installed-wheel suite: **105 passed**, 4.51 seconds. These are two runs of the same suite, not 210 distinct tests. `pip check` passed in both environments. [Machine-readable verification](evidence/T01_VERIFICATION.json) records exact suite metadata, versions and code/fixture/config digests.

The standalone MCP compatibility fixture registers only `foundation_probe`, sends `41`, receives `42` in a validated structured result, and rejects an invalid object argument. It proves SDK compatibility over subprocess pipes; it is not the T04 FlowTrace tool interface and makes no desktop-host or REST parity claim.

Engine tests block socket connections, and their fixture also fails on a caught network attempt. The MCP subprocess test is separate because Windows asyncio may use local wakeup sockets; the tested MCP transport is stdio. Tests do not call external services.

Earlier failed checks are retained in ignored run artifacts: a test-source bytes-literal encoding error; 26 failures including a meta-schema network attempt blocked by tests; and three remaining dialect/reference/fixture issues. The network failure was caused by `jsonschema.extend` not preserving the OpenAPI class's offline `check_schema` override. Schema checking now uses the original dialect class and its bundled registry before the directional extension is used. Default response traversal and custom-dialect classification were corrected; the path-template fixture gained its required parameter declaration. Final and fresh-environment runs passed without relaxing network guards.

## Exact dependency selection

| Component | Pinned/observed selection | Validation scope |
|---|---|---|
| Python | 3.12.6 | Both local environments and all tests |
| Pydantic | 2.14.4 | DTO validation and JSON Schema round trips |
| openapi-spec-validator / openapi-schema-validator | 0.9.0 / 0.9.0 | Both supported dialects and local-only reference controls |
| jsonschema / referencing | 4.26.0 / 0.37.0 | Strict validators, generated schemas and registry boundaries |
| Official MCP SDK / mcp-types | 2.3.0 / 2.3.0 | Actual stdio subprocess compatibility |
| Pytest / AnyIO | 9.2.0 / 4.16.0 | Automated tests / SDK transport |
| setuptools | 84.2.1 | Editable and wheel builds |
| Node / npm | 22.20.0 / 10.9.3 | Available local tools |
| Future Next.js / React / React DOM | 16.4.6 / 19.3.1 / 19.3.1 | Exact frontend selection; registry engine/peer requirements match Node 22 and React 19. No UI installed/built; T05 must validate the actual app and lock its full dependency graph |

The frontend selection is recorded rather than creating a premature frontend project. No FastAPI product dependency or server is needed for this pure T01 slice; SDK transitive Starlette/uvicorn packages do not constitute a FlowTrace API.

Primary references consulted: [official SDK installation](https://py.sdk.modelcontextprotocol.io/get-started/installation/), [official SDK client transports](https://py.sdk.modelcontextprotocol.io/client/transports/), [OpenAPI payload validators](https://openapi-schema-validator.readthedocs.io/en/latest/validation.html), [OpenAPI document validator](https://openapi-spec-validator.readthedocs.io/en/latest/python.html), and [Next.js runtime prerequisites](https://nextjs.org/docs/app/getting-started/installation). Exact registry metadata and the installed package code were checked before selecting versions.

## Limits and stop boundary

This is one-operation JSON body validation. Parameter serialization, headers/query validation, contract revision selection APIs, log/JSONL intake, redaction-before-persistence, SQLite, correlation/workflows, graphs, REST, product MCP tools, UI, the three-service demo and T07 release/performance gates remain unimplemented or NOT RUN.

Inputs must already be sanitized. This is not a universal secret/PII redactor or an evidence-authenticity verifier. Partial redaction conservatively skips the entire selected body. Unsupported keywords anywhere in that body schema conservatively skip it; unrelated supported operation schemas remain usable. Custom dialects conservatively mark the selected contract unsupported. Cyclic schemas and reference assertion siblings requiring conjunction are outside this T01 profile; OAS 3.0 Reference Object sibling semantics remain dialect-specific. There is no assertion of full OpenAPI conformance.

Bounds: input at most 10 MiB, JSON depth 32 / 50,000 nodes, expansion depth 64 / 16 reference hops / 20,000 expanded nodes, at most 200 validator errors. Exceeding the error cap fails explicitly rather than returning an apparently complete truncated report. Required-field duplicates are deduplicated without discarding their evidence.

The fixture control script analyzes saved synthetic observations. It does not execute Payments or prove a code fix. No full D01/D02 integration success, production correction, desktop-client compatibility, UI build, benchmark or organizer eligibility is claimed. Detailed organizer/submission/licensing confirmation remains external to this T01 acceptance.

**T01 acceptance: PASS for the defined foundation scope. Stop here. T02 requires a separate instruction.**
