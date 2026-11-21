import test from "node:test";
import assert from "node:assert/strict";
import { RequestGate } from "../lib/request-gate.ts";

test("superseding a selection aborts its request and rejects a late result", () => {
  const gate = new RequestGate();
  const first = gate.begin();
  const second = gate.begin();
  assert.equal(first.signal.aborted, true);
  assert.equal(first.current(), false);
  assert.equal(second.current(), true);
});
test("clearing the session invalidates every result even if the transport ignores abort", () => {
  const gate = new RequestGate();
  const request = gate.begin();
  gate.cancel();
  assert.equal(request.current(), false);
  assert.equal(request.signal.aborted, true);
});
