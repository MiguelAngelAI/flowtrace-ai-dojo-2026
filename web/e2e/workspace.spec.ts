import { test, expect, type Page } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";
import { readdir, mkdir, readFile, writeFile } from "node:fs/promises";
import { resolve } from "node:path";
import { execFileSync } from "node:child_process";
import type { AnalysisResult } from "../lib/generated";
const token=process.env.FLOWTRACE_E2E_TOKEN!;
const api="http://127.0.0.1:8000/api/v1";
const run = process.env.FLOWTRACE_E2E_RUN;
if(run && !/^[a-z0-9-]+$/.test(run)) throw new Error("Invalid local test run name");
const artifacts=resolve(`../artifacts/${run || "t05"}`);
const shots=resolve(run ? `../output/playwright/${run}/screenshots` : "../output/playwright/screenshots");

test.beforeAll(async()=>{
 execFileSync(resolve("../.venv/Scripts/python.exe"),["scripts/t05_browser_fixtures.py"],{cwd:".."});
 await mkdir(shots,{recursive:true});await mkdir(artifacts,{recursive:true});
});
test.beforeEach(async({page})=>{
 await page.route("**/*",route=>{
  const url=new URL(route.request().url());
  if(url.hostname!=="127.0.0.1")throw new Error("Unexpected external browser request");
  return route.continue();
 });
 await page.goto("/");await page.waitForLoadState("networkidle");
});
async function session(page:Page,value=token){
 await page.getByLabel("Local session token",{exact:true}).fill(value);await page.getByRole("button",{name:"Use token",exact:true}).click();
 await expect(page.getByLabel("Local session token",{exact:true})).toHaveCount(0);
}
async function create(page:Page,name:string){
 await page.getByLabel("New investigation",{exact:true}).fill(name);await page.getByRole("button",{name:"Create case",exact:true}).click();
 await expect(page.getByRole("heading",{name,exact:true})).toBeVisible();
}
async function load(page:Page,scenario:string){
 await session(page);await create(page,`${scenario} saved observations`);
 const folder=resolve(`../artifacts/t05/fixtures/${scenario}`);const files=(await readdir(folder)).sort();
 await page.getByLabel("Evidence files",{exact:true}).setInputFiles(files.map(file=>resolve(folder,file)));
 for(const file of files){
  const row=page.getByRole("group",{name:file,exact:true});
  const kind=file.includes(".openapi.")?"openapi_json":file.includes(".workflow.")?"workflow_json":file.endsWith(".jsonl")?"events_jsonl":"events_json";
  await row.getByRole("combobox",{name:"File type",exact:true}).selectOption(kind);
  if(kind!=="workflow_json"){
   await row.getByLabel("Service",{exact:true}).fill(file.split(".")[0]);
   await row.getByLabel("Environment",{exact:true}).fill("demo");await row.getByLabel("API version",{exact:true}).fill("1");
  }
 }
 const imported=page.waitForResponse(r=>r.url().endsWith("/imports")&&r.request().method()==="POST");
 await page.getByRole("button",{name:"Import into revision 0",exact:true}).click();
 const response=await imported;expect(response.ok(),await response.text()).toBeTruthy();
 await expect(page.getByText(/Import: .*Revision 1/)).toBeVisible();
}
async function analyze(page:Page,namespace="trace_id"):Promise<AnalysisResult>{
 const response=page.waitForResponse(r=>r.url().endsWith("/analyses")&&r.request().method()==="POST");
 await page.locator(".transaction-list button").filter({hasText:namespace}).first().click();
 const actual=await response;expect(actual.ok(),await actual.text()).toBeTruthy();
 const result=(await actual.json()).data as AnalysisResult;
 await expect(page.getByRole("heading",{name:"Transaction flow",exact:true})).toBeVisible();
 await expect(page.locator(".react-flow__node")).toHaveCount(result.graph.nodes.length);
 return result;
}
async function screenshot(page:Page,name:string){
 await expect(page.getByLabel("Local session token",{exact:true})).toHaveCount(0);
 await page.screenshot({path:resolve(shots,name+".png"),fullPage:true,animations:"disabled"});
}
async function selectViolation(page:Page,result:AnalysisResult){
 const finding=result.findings.find(f=>f.rule_id==="REQ_REQUIRED_FIELD")!;expect(finding).toBeTruthy();
 await page.locator(`[data-finding-id="${finding.id}"]`).click();
 await expect(page.getByTestId("finding-detail")).toContainText(finding.description);
 return finding;
}

test("D01 JSONL import, graph, finding and exact observation/contract provenance",async({page,browser})=>{
 const errors:string[]=[];page.on("pageerror",e=>errors.push(e.message));
 await load(page,"D01");const result=await analyze(page);
 expect(result.graph.nodes).toHaveLength(4);expect(result.graph.edges).toHaveLength(3);
 await expect(page.locator(".react-flow__edge")).toHaveCount(3);
 await expect(page.getByText("not applicable",{exact:true})).toBeVisible();
 expect(result.findings.some(f=>f.rule_id==="WORKFLOW_EXPECTED_BUT_NOT_OBSERVED")).toBeFalsy();
 const finding=await selectViolation(page,result);
 await screenshot(page,"d01-investigation");
 await page.locator(".understand-panel").screenshot({path:resolve(shots,"d01-understand-it.png"),animations:"disabled"});
 await page.locator(".trace-panel").screenshot({path:resolve(shots,"d01-transaction-flow.png"),animations:"disabled"});
 for(const [button,ids,role] of [["Inspect observation",finding.observation_evidence_ids,"Observed evidence"],["Inspect expectation",finding.expectation_evidence_ids!,"Contract expectation"]] as const){
  const response=page.waitForResponse(r=>r.url().includes("/evidence?"));
  await page.getByRole("button",{name:button,exact:true}).click();
  const items=(await (await response).json()).data.evidence;
  const inspector=page.getByRole("region",{name:"Evidence inspector"});await expect(inspector).toContainText(role);
  for(const item of items){
   expect(ids).toContain(item.reference.evidence_id);
   expect(result.evidence.find(ref=>ref.evidence_id===item.reference.evidence_id)).toEqual(item.reference);
   await expect(inspector.locator(`[data-evidence-id="${item.reference.evidence_id}"]`)).toContainText(item.reference.locator);
   await expect(inspector.locator(`[data-evidence-id="${item.reference.evidence_id}"] pre`)).toHaveText(JSON.stringify(item.excerpt,null,2));
  }
  await screenshot(page,button==="Inspect observation"?"d01-observed-evidence":"d01-contract-expectation");
 }
 await page.getByRole("button",{name:"Close evidence inspector"}).click();
 await page.locator(".operation-list button").filter({hasText:"payments"}).click();
 await expect(page.getByRole("region",{name:"Evidence inspector"})).toContainText("requestBody");
 expect(errors).toEqual([]);
 await writeFile(resolve(artifacts,"browser-version.json"),JSON.stringify({browser:browser.version(),engine:result.engine_version,case:result.investigation_id,revision:result.revision},null,2));
});

test("D02 JSON import keeps supported checks and verification scope honest",async({page})=>{
 await load(page,"D02");const result=await analyze(page);
 expect(result.graph.nodes).toHaveLength(6);expect(result.graph.edges).toHaveLength(5);expect(result.findings.filter(f=>f.category==="contract_violation")).toHaveLength(0);
 await expect(page.getByText("No violations detected in supported checks",{exact:true})).toBeVisible();
 await expect(page.getByText(/Fix verification:.*not_tested/).first()).toBeVisible();
 expect(result.workflow.every(step=>step.status==="observed")).toBeTruthy();
 await expect(page.getByText("System healthy",{exact:true})).toHaveCount(0);
 await screenshot(page,"d02-supported-checks");
});

test("uncaptured body remains insufficient evidence with resolvable references",async({page})=>{
 await load(page,"unknown");const result=await analyze(page);expect(result.outcome).toBe("insufficient_evidence");
 await expect(page.getByText("Insufficient evidence",{exact:true})).toBeVisible();
 const unknown=result.findings.find(f=>f.category==="insufficient_evidence")!;
 await page.locator(`[data-finding-id="${unknown.id}"]`).click();
 await page.getByRole("button",{name:"Inspect observation",exact:true}).click();
 await expect(page.getByRole("region",{name:"Evidence inspector"})).toContainText("not_captured");
 await screenshot(page,"insufficient-evidence");
});

test("missing evidence from a deleted case clears the excerpt and reports unavailability",async({page,request})=>{
 await load(page,"D01");const result=await analyze(page);await selectViolation(page,result);
 expect((await request.delete(`${api}/investigations/${result.investigation_id}`,{headers:{Authorization:`Bearer ${token}`}})).ok()).toBeTruthy();
 await page.getByRole("button",{name:"Inspect observation",exact:true}).click();
 const inspector=page.getByRole("region",{name:"Evidence inspector"});await expect(inspector.getByRole("heading",{name:"Evidence unavailable"})).toBeVisible();
 await expect(inspector.locator("pre")).toHaveCount(0);await screenshot(page,"evidence-unavailable");
});

test("backend failure and wrong token never produce a successful case",async({page})=>{
 await session(page,"invalid-local-token-for-test-only-0000000000");
 await page.getByLabel("New investigation",{exact:true}).fill("Denied case");await page.getByRole("button",{name:"Create case",exact:true}).click();
 await expect(page.locator(".global-error[role=alert]")).toContainText("Access denied");
 await expect(page.getByRole("heading",{name:"Denied case",exact:true})).toHaveCount(0);
 await page.getByRole("button",{name:"Clear session"}).click();await session(page);
 await page.route("**/api/v1/investigations",route=>route.abort("connectionrefused"));
 await page.getByRole("button",{name:"Create case",exact:true}).click();await expect(page.locator(".global-error[role=alert]")).toContainText("Cannot reach the local backend");
 await screenshot(page,"backend-unavailable");
});

test("late evidence and analysis cannot survive transaction or session changes",async({page})=>{
 await load(page,"D01");const result=await analyze(page);await selectViolation(page,result);
 let release!:()=>void;const barrier=new Promise<void>(resolve=>release=resolve);
 let received!:()=>void;const ready=new Promise<void>(resolve=>received=resolve);
 await page.route("**/evidence?*",async route=>{const response=await route.fetch();received();await barrier;await route.fulfill({response}).catch(()=>{});});
 await page.getByRole("button",{name:"Inspect observation",exact:true}).click();await ready;
 await expect(page.getByText("Loading exact source references…")).toBeVisible();
 await analyze(page,"trace_id");release();
 await expect(page.getByRole("region",{name:"Evidence inspector"})).toHaveCount(0);
 await page.unroute("**/evidence?*");
 let releaseAnalysis!:()=>void;const pending=new Promise<void>(resolve=>releaseAnalysis=resolve);
 let receivedAnalysis!:()=>void;const analysisReady=new Promise<void>(resolve=>receivedAnalysis=resolve);
 await page.route("**/analyses",async route=>{const response=await route.fetch();receivedAnalysis();await pending;await route.fulfill({response}).catch(()=>{});});
 await page.locator(".transaction-list button").filter({hasText:"trace_id"}).click();await analysisReady;
 await page.getByRole("button",{name:"Clear session"}).click();releaseAnalysis();
 await expect(page.getByRole("heading",{name:"Transaction flow",exact:true})).toHaveCount(0);
 await expect(page.locator(".react-flow__node")).toHaveCount(0);
 expect(await page.evaluate(()=>({local:localStorage.length,session:sessionStorage.length,cookie:document.cookie}))).toEqual({local:0,session:0,cookie:""});
});

test("stale revision rejects import and refresh invalidates selections",async({page,request})=>{
 await load(page,"D01");const result=await analyze(page);await selectViolation(page,result);
 const record=JSON.parse(await readFile(resolve("../artifacts/t05/fixtures/D02/inventory.events.json"),"utf8"));
 const imported=await request.post(`${api}/investigations/${result.investigation_id}/imports`,{headers:{Authorization:`Bearer ${token}`},multipart:{manifest:JSON.stringify({base_revision:1,files:[{upload_id:"later",kind:"events_json",service:"inventory",environment:"demo",api_version:"1"}]}),later:{name:"later.json",mimeType:"application/json",buffer:Buffer.from(JSON.stringify(record))}}});expect(imported.ok(),await imported.text()).toBeTruthy();
 await page.getByText("Import evidence",{exact:false}).first().click();
 await page.getByLabel("Evidence files",{exact:true}).setInputFiles(resolve("../artifacts/t05/fixtures/D02/inventory.events.json"));
 const row=page.getByRole("group",{name:"inventory.events.json",exact:true});await row.getByLabel("Service",{exact:true}).fill("inventory");await row.getByLabel("Environment",{exact:true}).fill("demo");await row.getByLabel("API version",{exact:true}).fill("1");
 await page.getByRole("button",{name:"Import into revision 1",exact:true}).click();
 await expect(page.locator(".global-error[role=alert]")).toContainText("The case changed");await expect(page.getByRole("heading",{name:"Transaction flow",exact:true})).toHaveCount(0);
 await screenshot(page,"stale-revision");
 await page.getByRole("button",{name:"Refresh case",exact:true}).click();await expect(page.locator(".case-identity")).toContainText("Revision 2");
});

test("hostile labels and source text render inertly",async({page})=>{
 await load(page,"hostile");const result=await analyze(page);expect(result.graph.nodes).toHaveLength(1);
 await expect(page.locator(".transaction-list")).toContainText('<img src=x onerror="window.injected=1">');
 await page.locator(".react-flow__node").click();const inspector=page.getByRole("region",{name:"Evidence inspector"});await expect(inspector).toContainText("<script>window.injected=1</script>");
 expect(await page.evaluate(()=>"injected" in window)).toBeFalsy();await expect(page.locator("main img")).toHaveCount(0);
 await screenshot(page,"hostile-labels-inert");
});

test("keyboard evidence navigation, automated accessibility and responsive layout",async({page})=>{
 await load(page,"D01");const result=await analyze(page);
 const summary=page.locator(".event-list summary");await summary.focus();await page.keyboard.press("Enter");
 const first=page.locator(".event-list button").first();await page.keyboard.press("Tab");await expect(first).toBeFocused();await page.keyboard.press("Enter");
 const heading=page.getByRole("heading",{name:"Evidence inspector",exact:true});await expect(heading).toBeFocused();
 await expect(page.locator(".evidence-item")).toHaveCount(result.graph.nodes[0].evidence_ids.length);await page.keyboard.press("Escape");await expect(heading).toHaveCount(0);await expect(first).toBeFocused();
 const accessibility=await new AxeBuilder({page}).withTags(["wcag2a","wcag2aa","wcag21aa"]).analyze();
 await writeFile(resolve(artifacts,"accessibility.json"),JSON.stringify(accessibility,null,2));expect(accessibility.violations).toEqual([]);
 await page.setViewportSize({width:390,height:844});
 await expect.poll(()=>page.evaluate(()=>{
  const graph=document.querySelector(".graph")!.getBoundingClientRect();
  return [...document.querySelectorAll(".react-flow__node")].every(node=>{const r=node.getBoundingClientRect();return r.left>=graph.left&&r.right<=graph.right&&r.top>=graph.top&&r.bottom<=graph.bottom;});
 })).toBeTruthy();await screenshot(page,"mobile-investigation");
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth)).toBeTruthy();
 await page.setViewportSize({width:800,height:600});expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth)).toBeTruthy();
 await page.reload();await expect(page.getByLabel("Local session token",{exact:true})).toBeVisible();await expect(page.getByRole("heading",{name:"Transaction flow",exact:true})).toHaveCount(0);
});

test("changing findings discards pending evidence and preserves source roles and root pointers",async({page})=>{
 await load(page,"D01");const result=await analyze(page);const finding=await selectViolation(page,result);
 let release!:()=>void;const barrier=new Promise<void>(resolve=>release=resolve);
 let received!:()=>void;const ready=new Promise<void>(resolve=>received=resolve);
 await page.route("**/evidence?*",async route=>{const response=await route.fetch();received();await barrier;await route.fulfill({response}).catch(()=>{});});
 await page.getByRole("button",{name:"Inspect observation",exact:true}).click();await ready;
 const other=result.findings.find(f=>f.id!==finding.id)!;await page.locator(`[data-finding-id="${other.id}"]`).click();release();
 await expect(page.getByRole("region",{name:"Evidence inspector"})).toHaveCount(0);await page.unroute("**/evidence?*");
 await page.getByRole("button",{name:"Inspect step 0",exact:true}).click();
 const inspector=page.getByRole("region",{name:"Evidence inspector"});await expect(inspector.locator(".source-role").filter({hasText:"Workflow expectation"}).first()).toBeVisible();
 await expect(inspector).toContainText('(document root, pointer "")');
 await page.setViewportSize({width:1000,height:700});await page.getByRole("button",{name:"Close evidence inspector"}).click();
 const trigger=page.getByRole("button",{name:"Inspect step 0",exact:true});await expect(trigger).toBeFocused();await page.keyboard.press("Enter");
 const heading=page.getByRole("heading",{name:"Evidence inspector",exact:true});await expect(heading).toBeInViewport();await page.keyboard.press("Escape");await expect(trigger).toBeFocused();
});

test("partial JSONL diagnostics, idempotence, exact large integers and bounded pagination",async({page})=>{
 await session(page);await create(page,"Bounded catalog");
 const records=Array.from({length:55},(_,i)=>({event_type:"request",direction:"request",trace_id:`trace-${String(i).padStart(2,"0")}`,request_id:`request-${i}`,http:{method:"POST",path:"/payments",request:{body:{state:"present",media_type:"application/json",value:{amount:"NUMERIC_SENTINEL"}}}}}));
 const text=records.map(row=>JSON.stringify(row).replace('"NUMERIC_SENTINEL"','9007199254740993')).join("\n")+"\ninvalid-json";
 const file={name:"partial.jsonl",mimeType:"application/json",buffer:Buffer.from(text)};
 await page.getByLabel("Evidence files",{exact:true}).setInputFiles(file);const row=page.getByRole("group",{name:"partial.jsonl",exact:true});
 await row.getByLabel("Service",{exact:true}).fill("payments");await row.getByLabel("Environment",{exact:true}).fill("demo");await row.getByLabel("API version",{exact:true}).fill("1");
 await page.getByRole("button",{name:"Import into revision 0",exact:true}).click();await expect(page.getByText(/Import: 55 accepted/)).toContainText("1 rejected");
 await expect(page.locator(".transaction-list button")).toHaveCount(50);await page.getByRole("button",{name:"Load more transactions",exact:true}).click();await expect(page.locator(".transaction-list button")).toHaveCount(55);await expect(page.getByRole("button",{name:"Load more transactions",exact:true})).toHaveCount(0);
 const result=await analyze(page);await page.locator(".react-flow__node").click();await expect(page.locator(".evidence-inspector pre")).toContainText("9007199254740993");await expect(page.locator(".evidence-inspector pre")).not.toContainText("9007199254740992");
 await page.locator(".source-inventory summary").click();await expect(page.locator(".source-inventory")).toContainText("INVALID_RECORD at /lines/56");
 await page.locator(".intake-panel>summary").click();await page.getByLabel("Evidence files",{exact:true}).setInputFiles(file);const again=page.getByRole("group",{name:"partial.jsonl",exact:true});await again.getByLabel("Service",{exact:true}).fill("payments");await again.getByLabel("Environment",{exact:true}).fill("demo");await again.getByLabel("API version",{exact:true}).fill("1");
 await page.getByRole("button",{name:"Import into revision 1",exact:true}).click();await expect(page.getByText(/Import: 55 accepted/)).toContainText("Identical import");await expect(page.locator(".case-identity")).toContainText("Revision 1");
 expect(result.revision).toBe(1);
});

test("confirmed case creation can recover when its subsequent read fails",async({page})=>{
 await session(page);
 await page.route("**/api/v1/investigations/*",route=>route.request().method()==="GET"?route.abort("connectionrefused"):route.fallback());
 await page.getByLabel("New investigation",{exact:true}).fill("Recoverable case");await page.getByRole("button",{name:"Create case",exact:true}).click();
 await expect(page.getByText(/Case created: .*Loading failed/)).toBeVisible();await expect(page.getByRole("button",{name:"Retry case load",exact:true})).toBeVisible();
 await page.unroute("**/api/v1/investigations/*");await page.getByRole("button",{name:"Retry case load",exact:true}).click();await expect(page.getByRole("heading",{name:"Recoverable case",exact:true})).toBeVisible();
});

test("a confirmed import remains recoverable after its case reload fails",async({page})=>{
 await session(page);await create(page,"Recoverable import");
 await page.getByLabel("Evidence files",{exact:true}).setInputFiles(resolve("../artifacts/t05/fixtures/D02/payments.events.json"));
 const row=page.getByRole("group",{name:"payments.events.json",exact:true});await row.getByLabel("Service",{exact:true}).fill("payments");await row.getByLabel("Environment",{exact:true}).fill("demo");await row.getByLabel("API version",{exact:true}).fill("1");
 await page.route("**/api/v1/investigations/*?revision=1",route=>route.abort("connectionrefused"));
 await page.getByRole("button",{name:"Import into revision 0",exact:true}).click();await expect(page.getByText(/Import saved as revision 1. Loading failed/)).toBeVisible();
 await expect(page.locator(".case-identity")).toContainText("Revision 0");
 await page.unroute("**/api/v1/investigations/*?revision=1");await page.getByRole("button",{name:"Retry case load",exact:true}).click();await expect(page.locator(".case-identity")).toContainText("Revision 1");
 await expect(page.locator(".transaction-list button")).toHaveCount(1);
});

test("a late analysis cannot replace a different transaction in the same revision",async({page,request})=>{
 await load(page,"D01");const initial=await analyze(page);
 const original=JSON.parse(await readFile(resolve("../artifacts/t05/fixtures/D02/payments.events.json"),"utf8"));original.forEach((record:Record<string,unknown>)=>record.trace_id="second-trace");
 const imported=await request.post(`${api}/investigations/${initial.investigation_id}/imports`,{headers:{Authorization:`Bearer ${token}`},multipart:{manifest:JSON.stringify({base_revision:1,files:[{upload_id:"second",kind:"events_json",service:"payments",environment:"demo",api_version:"1"}]}),second:{name:"second.json",mimeType:"application/json",buffer:Buffer.from(JSON.stringify(original))}}});expect(imported.ok()).toBeTruthy();
 await page.getByRole("button",{name:"Refresh case",exact:true}).click();await expect(page.locator(".transaction-list button")).toHaveCount(2);
 let release!:()=>void;const barrier=new Promise<void>(resolve=>release=resolve);let received!:()=>void;const ready=new Promise<void>(resolve=>received=resolve);let first=true;
 await page.route("**/analyses",async route=>{if(!first)return route.fallback();first=false;const response=await route.fetch();received();await barrier;await route.fulfill({response}).catch(()=>{});});
 await page.locator(".transaction-list button").filter({hasText:"trace-a"}).click();await ready;
 const second=page.waitForResponse(r=>r.url().endsWith("/analyses")&&r.request().postData()?.includes("second-trace")===true);await page.locator(".transaction-list button").filter({hasText:"second-trace"}).click();await second;
 await expect(page.locator(".transaction-value")).toHaveText("second-trace");release();
 await expect(page.locator(".transaction-list button[aria-pressed=true]")).toContainText("second-trace");await expect(page.locator(".transaction-value")).toHaveText("second-trace");
});


test("case identity can be copied and reopened at an immutable revision",async({page,context})=>{
 await context.grantPermissions(["clipboard-read","clipboard-write"]);
 await load(page,"D01");const analysis=await analyze(page);
 await page.getByRole("button",{name:"Copy case ID",exact:true}).click();
 await expect.poll(()=>page.evaluate(()=>navigator.clipboard.readText())).toBe(analysis.investigation_id);
 await expect(page.getByText("Case ID copied",{exact:true})).toBeVisible();
 await page.getByRole("button",{name:"Clear session",exact:true}).click();await session(page);
 await page.locator(".case-toolbar details>summary").click();
 await page.getByLabel("Case ID",{exact:true}).fill(analysis.investigation_id);
 await page.getByLabel("Revision (optional)",{exact:true}).fill("0");await page.getByRole("button",{name:"Open case",exact:true}).click();
 await expect(page.locator(".case-identity")).toContainText("Revision 0");await expect(page.locator(".transaction-list button")).toHaveCount(0);
 await page.getByRole("button",{name:"Refresh case",exact:true}).click();await expect(page.locator(".case-identity")).toContainText("Revision 1");await expect(page.locator(".transaction-list button")).toHaveCount(1);
});


test("graph zoom, fit, relationship inspection and evidence retry use real data",async({page})=>{
 await load(page,"D01");const result=await analyze(page);
 const viewport=page.locator(".react-flow__viewport");const before=await viewport.getAttribute("style");
 await page.locator(".react-flow__controls-zoomin").click();await expect(viewport).not.toHaveAttribute("style",before!);
 const zoomed=await viewport.getAttribute("style");await page.locator(".react-flow__controls-zoomout").click();await expect(viewport).not.toHaveAttribute("style",zoomed!);
 const graph=await page.locator(".graph").boundingBox();
 const beforePan=await viewport.getAttribute("style");await page.mouse.move(graph!.x+20,graph!.y+20);await page.mouse.down();await page.mouse.move(graph!.x+170,graph!.y+60,{steps:10});await page.mouse.up();await expect(viewport).not.toHaveAttribute("style",beforePan!);
 await page.locator(".react-flow__controls-fitview").click();
 await expect.poll(()=>page.evaluate(()=>{const g=document.querySelector(".graph")!.getBoundingClientRect();return [...document.querySelectorAll(".react-flow__node")].every(node=>{const r=node.getBoundingClientRect();return r.left>=g.left&&r.right<=g.right&&r.top>=g.top&&r.bottom<=g.bottom;});})).toBeTruthy();
 const edge=result.graph.edges[0];await page.locator(`.react-flow__edge[data-id="${edge.id}"]`).click();
 const inspector=page.getByRole("region",{name:"Evidence inspector"});
 await expect(inspector.locator(".evidence-item")).toHaveCount(edge.supporting_evidence_ids.length);
 for(const id of edge.supporting_evidence_ids)await expect(inspector.locator(`[data-evidence-id="${id}"]`)).toBeVisible();
 await page.getByRole("button",{name:"Close evidence inspector"}).click();
 await page.route("**/evidence?*",route=>route.abort("connectionrefused"));
 await page.locator(".event-list>summary").click();const trigger=page.locator(".event-list button").first();await trigger.focus();await page.keyboard.press("Enter");await expect(inspector).toContainText("Evidence unavailable");
 await page.unroute("**/evidence?*");await page.getByRole("button",{name:"Retry evidence",exact:true}).focus();await page.keyboard.press("Enter");
 await expect(inspector.locator(".evidence-item").first()).toBeVisible();await expect(inspector.getByRole("alert")).toHaveCount(0);await expect(inspector.getByRole("heading",{name:"Evidence inspector",exact:true})).toBeFocused();await page.keyboard.press("Escape");await expect(trigger).toBeFocused();
});

test("session switching and explicit contract selection preserve case revisions",async({page})=>{
 await load(page,"D01");const original=await analyze(page);
 await page.locator(".case-manager>summary").click();await create(page,"Second case");
 await expect(page.locator(".transaction-list button")).toHaveCount(0);
 await page.locator(".case-manager>summary").click();await page.getByRole("combobox",{name:"This session",exact:true}).selectOption(original.investigation_id);
 await expect(page.locator(".case-identity")).toContainText(original.investigation_id);await expect(page.locator(".transaction-list button")).toHaveCount(1);
 const contract=JSON.parse(await readFile(resolve("../artifacts/t05/fixtures/D01/payments.openapi.json"),"utf8"));contract.info.description="Alternative imported contract revision";
 await page.locator(".intake-panel>summary").click();await page.getByLabel("Evidence files",{exact:true}).setInputFiles({name:"alternative.openapi.json",mimeType:"application/json",buffer:Buffer.from(JSON.stringify(contract))});
 const row=page.getByRole("group",{name:"alternative.openapi.json",exact:true});await row.getByRole("combobox",{name:"File type",exact:true}).selectOption("openapi_json");
 for(const [label,value] of [["Service","payments"],["Environment","demo"],["API version","1"]])await row.getByLabel(label,{exact:true}).fill(value);
 await page.getByRole("button",{name:"Import into revision 1",exact:true}).click();await expect(page.locator(".case-identity")).toContainText("Revision 2");
 await page.locator(".intake-panel>summary").click();await page.getByText("Contract selection for the next revision",{exact:true}).click();
 const select=page.getByRole("combobox",{name:"payments / demo / 1",exact:true});
 const option=select.locator("option").filter({hasText:"alternative.openapi.json"});const sourceId=await option.getAttribute("value");await select.selectOption(sourceId!);
 await page.getByRole("button",{name:"Import into revision 2",exact:true}).click();await expect(page.locator(".case-identity")).toContainText("Revision 3");
 await page.locator(".source-inventory>summary").click();await expect(page.locator(".source-inventory .mono").filter({hasText:"payments / demo / 1"})).toContainText(`${sourceId}`);await expect(page.locator(".source-inventory .mono").filter({hasText:"payments / demo / 1"})).toContainText("explicit");
});

test("operation catalog pagination opens the exact selected contract operation",async({page})=>{
 await session(page);await create(page,"Operation catalog");
 const paths=Object.fromEntries(Array.from({length:55},(_,i)=>[`/op-${String(i).padStart(2,"0")}`,{get:{responses:{"200":{description:"OK"}}}}]));
 const contract={openapi:"3.0.3",info:{title:"Synthetic catalog",version:"1"},paths};
 await page.getByLabel("Evidence files",{exact:true}).setInputFiles({name:"catalog.json",mimeType:"application/json",buffer:Buffer.from(JSON.stringify(contract))});
 const row=page.getByRole("group",{name:"catalog.json",exact:true});await row.getByRole("combobox",{name:"File type",exact:true}).selectOption("openapi_json");
 for(const [label,value] of [["Service","catalog"],["Environment","demo"],["API version","1"]])await row.getByLabel(label,{exact:true}).fill(value);
 await page.getByRole("button",{name:"Import into revision 0",exact:true}).click();await expect(page.locator(".operation-list button")).toHaveCount(50);
 await page.getByRole("button",{name:"Load more operations",exact:true}).click();await expect(page.locator(".operation-list button")).toHaveCount(55);await expect(page.getByRole("button",{name:"Load more operations",exact:true})).toHaveCount(0);
 const operation=page.locator(".operation-list button").last();const path=await operation.locator("strong").innerText();await operation.click();
 const inspector=page.getByRole("region",{name:"Evidence inspector"});await expect(inspector).toContainText("Contract expectation");await expect(inspector.locator('[data-testid="source-locator"]')).toContainText(`/paths/${path.replace("GET ","").replaceAll("/","~1")}/get`);
});

test("custom redaction and paged workflow references retain exact evidence",async({page})=>{
 await session(page);await create(page,"Redacted workflow evidence");
 const rows=Array.from({length:55},(_,i)=>({event_type:"request",direction:"request",trace_id:"shared",request_id:`r-${i}`,http:{method:"POST",path:"/payments",request:{body:{state:"present",media_type:"application/json",value:{private_note:"REDACTION_SENTINEL",amount:1}}}}}));
 const workflow={schema_version:"1.0",workflow_id:"single-step",environment:"demo",steps:[{id:"payment",service:"payments",method:"POST",path:"/payments"}],dependencies:[]};
 await page.getByLabel("Evidence files",{exact:true}).setInputFiles([{name:"records.json",mimeType:"application/json",buffer:Buffer.from(JSON.stringify(rows))},{name:"workflow.json",mimeType:"application/json",buffer:Buffer.from(JSON.stringify(workflow))}]);
 const row=page.getByRole("group",{name:"records.json",exact:true});for(const [label,value] of [["Service","payments"],["Environment","demo"],["API version","1"]])await row.getByLabel(label,{exact:true}).fill(value);
 await row.getByText("Additional redaction pointers",{exact:true}).click();await row.getByLabel("JSON pointers, one per line",{exact:true}).fill("/http/request/body/value/private_note");
 await page.getByRole("group",{name:"workflow.json",exact:true}).getByRole("combobox",{name:"File type",exact:true}).selectOption("workflow_json");
 await page.getByRole("button",{name:"Import into revision 0",exact:true}).click();await expect(page.locator(".transaction-list button")).toHaveCount(1);const result=await analyze(page);
 const ids=result.workflow[0].evidence_ids;expect(ids.length).toBeGreaterThan(50);await page.getByRole("button",{name:"Inspect step payment",exact:true}).click();
 const inspector=page.getByRole("region",{name:"Evidence inspector"});await expect(inspector.locator(".evidence-item")).toHaveCount(50);await expect(inspector).not.toContainText("REDACTION_SENTINEL");
 await expect(inspector).toContainText("Redacted fields remain unavailable");await page.getByRole("button",{name:"More references",exact:true}).click();await expect(inspector.locator(".evidence-item")).toHaveCount(ids.length-50);
 for(const id of ids.slice(50))await expect(inspector.locator(`[data-evidence-id="${id}"]`)).toBeVisible();
 await page.getByRole("button",{name:"Previous references",exact:true}).click();await expect(inspector.locator(".evidence-item")).toHaveCount(50);await expect(inspector.locator(`[data-evidence-id="${ids[0]}"]`)).toBeVisible();
});

test("clipboard denial has an actionable state and the workspace survives zoom",async({page})=>{
 await load(page,"D01");await analyze(page);
 await page.evaluate(()=>Object.defineProperty(navigator,"clipboard",{value:{writeText:()=>Promise.reject(new Error("Permission denied"))},configurable:true}));
 await page.getByRole("button",{name:"Copy case ID",exact:true}).click();await expect(page.getByText("Copy unavailable. Select the case ID to copy it manually.",{exact:true})).toBeVisible();
 const manual=page.getByLabel("Case ID for manual copy",{exact:true});await expect(manual).toBeFocused();expect(await manual.evaluate((el:HTMLInputElement)=>el.selectionStart===0&&el.selectionEnd===el.value.length)).toBeTruthy();
 await page.setViewportSize({width:1280,height:900});await page.evaluate(()=>document.documentElement.style.zoom="2");
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth)).toBeTruthy();
 await page.evaluate(()=>document.documentElement.style.zoom="1");await page.setViewportSize({width:640,height:450});expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth)).toBeTruthy();
 await page.locator(".event-list>summary").click();const event=page.locator(".event-list button").first();await event.focus();await page.keyboard.press("Enter");await expect(page.getByRole("heading",{name:"Evidence inspector",exact:true})).toBeInViewport();await page.keyboard.press("Escape");await expect(event).toBeFocused();
});


test("entry guidance, empty workspace and rejected imports stay actionable",async({page})=>{
 await expect(page.getByText("Paste the token from your local backend. Reloading clears it.",{exact:true})).toBeVisible();await expect(page.getByRole("button",{name:"Create case",exact:true})).toBeDisabled();
 await expect(page.getByLabel("Local session token",{exact:true})).toHaveValue("");await page.screenshot({path:resolve(shots,"workspace-entry.png"),fullPage:true});
 await session(page);await create(page,"New investigation");await expect(page.getByText("No transactions yet. Import event observations to populate this list.",{exact:true})).toBeVisible();await screenshot(page,"empty-investigation");
 await page.getByLabel("Evidence files",{exact:true}).setInputFiles({name:"invalid.json",mimeType:"application/json",buffer:Buffer.from("not-json")});
 await page.getByRole("button",{name:"Import into revision 0",exact:true}).click();await expect(page.locator(".global-error[role=alert]")).toContainText("The request was rejected");await expect(page.locator(".case-identity")).toContainText("Revision 0");await expect(page.locator(".transaction-list button")).toHaveCount(0);
 await screenshot(page,"rejected-import");
});

test("HTTP example import remains excluded from observed transactions",async({page})=>{
 await session(page);await create(page,"Example intake");
 const example={event_type:"request",direction:"request",trace_id:"example-only",http:{method:"POST",path:"/payments",request:{body:{state:"present",media_type:"application/json",value:{amount:1}}}}};
 await page.getByLabel("Evidence files",{exact:true}).setInputFiles({name:"example.json",mimeType:"application/json",buffer:Buffer.from(JSON.stringify(example))});
 const row=page.getByRole("group",{name:"example.json",exact:true});await row.getByRole("combobox",{name:"File type",exact:true}).selectOption("http_example_json");for(const [label,value] of [["Service","payments"],["Environment","demo"],["API version","1"]])await row.getByLabel(label,{exact:true}).fill(value);
 await page.getByRole("button",{name:"Import into revision 0",exact:true}).click();await expect(page.getByText(/Import: 1 accepted/)).toBeVisible();await expect(page.locator(".transaction-list button")).toHaveCount(0);await expect(page.getByText(/1 examples excluded/)).toBeVisible();
 await page.locator(".source-inventory>summary").click();await expect(page.locator(".source-inventory")).toContainText("http_example_json");
});
