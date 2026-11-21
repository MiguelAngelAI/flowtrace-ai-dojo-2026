import test from "node:test";
import assert from "node:assert/strict";
import { request, ApiError } from "../lib/api.ts";

test("foreign case/revision response is rejected before it can be displayed", async () => {
  const previous = globalThis.fetch;
  globalThis.fetch = async () => new Response(JSON.stringify({schema_version:"1.0",request_id:"r",investigation_id:"b",revision:2,data:{},error:null}));
  try { await assert.rejects(request("x", "/investigations/a", {}, {id:"a",revision:1}), (e: unknown) => e instanceof ApiError && e.code === "RESPONSE_MISMATCH"); }
  finally {globalThis.fetch = previous;}
});
test("API destination cannot be changed by a path and errors do not echo server text", async () => {
  await assert.rejects(request("x", "https://evil.example", {}), (e: unknown) => e instanceof ApiError && e.code === "INVALID_PATH");
  const previous = globalThis.fetch;
  globalThis.fetch = async (url, options) => {
    assert.equal(url, "http://127.0.0.1:8000/api/v1/investigations");
    assert.equal(options?.redirect, "error"); assert.equal(options?.credentials, "omit");
    return new Response(JSON.stringify({error:"raw private content"}), {status:500});
  };
  try {await assert.rejects(request("x", "/investigations", {}), (error: unknown) => error instanceof ApiError && error.code === "BACKEND_ERROR");}
  finally {globalThis.fetch = previous;}
});

test("a valid envelope cannot hide an invalid case projection", async () => {
 const previous=globalThis.fetch;
 globalThis.fetch=async()=>new Response(JSON.stringify({schema_version:"1.0",request_id:"r",investigation_id:"a",revision:1,data:{id:"b",investigation_id:"b",revision:1},error:null}));
 try {await assert.rejects(request("x","/investigations/a",{},{id:"a",revision:1}));}finally{globalThis.fetch=previous;}
});
test("a wrong analysis selector is rejected even within the same case/revision", async () => {
 const previous=globalThis.fetch;
 const selector={environment:"demo",identifier_namespace:"trace_id",identifier_value:"requested"};
 const data={analysis_id:"analysis",investigation_id:"a",revision:1,selector:{...selector},config:{},outcome:"insufficient_evidence",event_ids:[],findings:[],coverage:[],graph:{nodes:[],edges:[],unresolved_links:[]},workflow:[],evidence:[],mermaid:"",technical_explanation:[]};
 globalThis.fetch=async()=>new Response(JSON.stringify({schema_version:"1.0",request_id:"r",investigation_id:"a",revision:1,data,error:null}));
 const read=()=>request("x","/investigations/a/analyses",{method:"POST",body:JSON.stringify({selector})},{id:"a",revision:1});
 try {
  // Prove the control satisfies the canonical schema before changing only identity.
  await assert.doesNotReject(read);
  data.selector.identifier_value="wrong";
  await assert.rejects(read,(e:unknown)=>e instanceof ApiError&&e.code==="RESPONSE_MISMATCH");
 }finally{globalThis.fetch=previous;}
});
