# T06 implementation plan

Scope: execute the existing three-service contract in an isolated ASGI sandbox,
then investigate the generated observations using unchanged REST/engine/MCP/UI.
No public execution endpoint, verification importer, engine rules or UI redesign.

1. Verify event HEAD and dependencies; run the accepted backend suite.
2. Add independently testable demo contracts, FastAPI services, fixed ASGI
   transport/capture and deterministic reset. Tests compare real responses and
   captured bodies for the defective and corrected Orders mappings.
3. Import each run through authenticated REST into distinct cases. Assert exact
   missing-currency provenance, conditional Inventory behavior and graph sources.
4. Write a separate local execution report with actual time, input/source hashes,
   request/response captures, computed assertions, case/revision IDs and exit code.
   The engine's imported-evidence verification remains `not_tested`.
5. Exercise the actual SDK client and existing browser against these executed
   cases; retain genuine screenshots separately from previous T05 artifacts.
6. Run regressions, dependency checks, scoped review and secret scan; update the
   progress record and commit locally. Stop before T07.

Planned files: `backend/flowtrace/demo/`, demo runner/browser helper scripts,
`tests/test_demo.py`, a T06 Playwright specification/configuration, setup/report
documentation and reviewed evidence manifest. Existing dependency locks suffice.

Verification: focused Pytest (including attempted network denial, deterministic
reruns/reset, forged verification and corrected-input controls), full Pytest,
actual official MCP subprocess tools, frontend schema/type/unit/build checks,
real Playwright and exact artifact hashes. Each result is recorded only after
execution. Generated run data and browser artifacts stay in ignored directories;
reviewed synthetic execution records may be included in documentation.

Baseline checkpoint: `2026-11-21T18:14:32-06:00`, America/Costa_Rica. Clean HEAD
`c8163458fa1f784cc7fcf375954a863525bf7eae`; branch `codex/event-20261120`.
Before editing, **277 tests passed in 47.50 seconds**, exit 0. No private prototype
or original repository was accessed. The pre-event disclosure remains unchanged.
