import test from "node:test";
import assert from "node:assert/strict";
import { parseEvidence, formatExcerpt, pointerLabel, sourceRole } from "../lib/evidence-format.ts";
test("source numeric tokens remain exact, including huge integers and precise decimals",()=>{
 const result=parseEvidence('{"integer":9007199254740993,"decimal":0.1234567890123456789,"scientific":1e400}');
 const rendered=formatExcerpt(result);
 assert.ok(rendered.includes("9007199254740993"));assert.ok(rendered.includes("0.1234567890123456789"));assert.ok(rendered.includes("1e400"));
});
test("root pointer is distinct from slash and source roles do not depend on a panel",()=>{
 assert.notEqual(pointerLabel(""),pointerLabel("/"));
 assert.equal(sourceRole("openapi_json"),"Contract expectation");assert.equal(sourceRole("events_jsonl"),"Observed evidence");assert.equal(sourceRole("workflow_json"),"Workflow expectation");assert.equal(sourceRole("http_example_json"),"Example evidence (not observed traffic)");
});
