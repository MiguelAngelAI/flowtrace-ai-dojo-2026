# Scenario oracles and verification gates

Use synthetic fixtures and bundled services only. Oracles are for tests/review;
the engine must never read an oracle or select diagnoses by fixture/scenario name.
Canonical semantics are in [ARCHITECTURE](ARCHITECTURE.md); reproduction commands
are in [DEVELOPMENT](DEVELOPMENT.md).

| Gate | Expected behavior and negative control |
|---|---|
| D01 — missing currency | Actual Orders mapping omits currency in Payments request. Request finding points to /currency and the selected required assertion. Observed Payments 422 / Orders 502 are not automatically contract violations. Four observed nodes/three edges; Inventory not applicable after failed payment. |
| D02 — corrected execution | Bundled mapping forwards currency and resets/reexecutes the flow. Six observed nodes/five edges; no violations in supported checks. Separate harness integration assertions pass; imported UI/MCP verification remains not_tested/schema_only. |
| D03 — type/range | String amount and out-of-range values produce supported discrepancies; valid numerical payloads pass without coercion. |
| D04 — response expectation | Unsupported/mismatched 500 and declared 422 remain distinguishable; no expectation means insufficient evidence, not guessed success. |
| D05 — availability | Missing capture, redacted/truncated/unparseable data, absent-on-wire, empty object and JSON null are distinct; unavailable values cannot prove a body violation. |
| D06 — candidate association | Explicit business rules can produce unique inferred candidates; timestamps/shared traces alone cannot establish causal hops. Multiple candidates remain unresolved. |
| D07 — intake/storage | JSON/JSONL provenance, partial diagnostics, idempotent repeats, stale revision conflict, limits, rollback, restart and immutable snapshots. No cross-source/case substitution. |
| D08 — retries/clock/duplicates | Conflicting IDs veto pairing; retries stay distinct; exact identified duplicates retain provenance; skew does not invent order or nearest-time causality. |
| D09 — ambiguity | Environment boundaries, reused roots, cycles and off-selection conflicting parents remain visible; narrowing a selection cannot manufacture certainty. |
| D10 — access and isolation | Wrong/missing token, hostile Host/Origin, remote/file refs, cross-case/revision IDs and secret-bearing inputs fail safely without persistence/leakage. |
| D11 — schema profile | Paired valid/invalid direction-sensitive 3.0/3.1 bodies; unsupported dialect/assertions and ambiguous routes/contracts produce explicit skips/unknowns. |
| D12 — untrusted output | Hostile source labels stay plain text; safe graph export; redaction does not become wire data; imported verification claims cannot certify execution. |

The executable test sources and [T01–T09 verification manifests](evidence/) own
observed results. The complete original scenario specifications, fixture layouts,
JSON examples and request/response/workflow oracles remain byte-for-byte in
[the archive](archive/pre-t09.1.jsonl), record `docs/DEMO_SCENARIOS.md`.

For D01, the executed bundled contract pointer is
`/components/schemas/Input/required/2`; the foundational Payment fixture uses
`/components/schemas/Payment/required/2`. Evidence must refer to the actual selected
source. Do not substitute the same-looking fixture pointer.

Release gates require backend regression, generated schema parity, frontend unit/
type/build, browser evidence/unknown/error journeys, actual MCP parity and the
fresh D01/D02 execution. Performance claims require fresh measured evidence.
A corrected payload alone is schema compatibility; even a successful bundled
integration says nothing about a production fix.
