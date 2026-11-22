import { test, expect, type Page } from "@playwright/test";
import { readFile, mkdir, writeFile } from "node:fs/promises";
import { resolve } from "node:path";
import type { AnalysisResult } from "../lib/generated";

type Run = {scenario:string; execution:{trace_id:string;started_at:string}; investigation:{investigation_id:string;revision:number;analysis:AnalysisResult;selector:unknown}};
type Index = {directory:string;report:{exit_status:number;runs:Run[]}};
const shots=resolve("../output/playwright/t06/screenshots");
let index:Index;
async function capture(page:Page,name:string){
 await page.locator(".react-flow__controls-fitview").click();
 await expect.poll(()=>page.locator(".react-flow__viewport").evaluate(element=>new DOMMatrixReadOnly(getComputedStyle(element).transform).a)).toBeGreaterThan(.3);
 await page.screenshot({path:resolve(shots,name),fullPage:true,animations:"disabled"});
}
test.beforeAll(async()=>{
 index=JSON.parse(await readFile(resolve("../artifacts/t06-browser/current.json"),"utf8")) as Index;
 expect(index.report.exit_status).toBe(0);
 await mkdir(shots,{recursive:true});
});
test.beforeEach(async({page})=>{
 await page.route("**/*",route=>{
  if(new URL(route.request().url()).hostname!=="127.0.0.1") throw new Error("Unexpected external browser request");
  return route.continue();
 });
 await page.goto("/");
 await page.getByLabel("Local session token",{exact:true}).fill(process.env.FLOWTRACE_E2E_TOKEN!);
 await page.getByRole("button",{name:"Use token",exact:true}).click();
 await expect(page.getByLabel("Local session token",{exact:true})).toHaveCount(0);
});

for(const scenario of ["D01","D02"]){
 test(`${scenario} freshly executed case, exact evidence and honest verification`,async({page,browser})=>{
  const run=index.report.runs.find(r=>r.scenario===scenario)!;
  const errors:string[]=[];page.on("pageerror",error=>errors.push(error.message));
  await page.locator(".case-toolbar details>summary").click();
  await page.getByLabel("Case ID",{exact:true}).fill(run.investigation.investigation_id);
  await page.getByLabel("Revision (optional)",{exact:true}).fill(String(run.investigation.revision));
  await page.getByRole("button",{name:"Open case",exact:true}).click();
  await expect(page.getByRole("heading",{name:`T06 ${scenario} ${scenario==="D01"?"failing":"corrected"} execution`,exact:true})).toBeVisible();
  const analysisResponse=page.waitForResponse(r=>r.url().endsWith("/analyses")&&r.request().method()==="POST");
  await page.locator(".transaction-list button").filter({hasText:"trace_id"}).filter({hasText:run.execution.trace_id}).click();
  const response=await analysisResponse;expect(response.ok()).toBeTruthy();
  const analysis=(await response.json()).data as AnalysisResult;
  expect(analysis).toEqual(run.investigation.analysis);
  await expect(page.locator(".react-flow__node")).toHaveCount(scenario==="D01"?4:6);
  await expect(page.locator(".react-flow__edge")).toHaveCount(scenario==="D01"?3:5);
  await expect(page.getByText(/Fix verification:.*not_tested/).first()).toBeVisible();
  await capture(page,`${scenario.toLowerCase()}-executed-investigation.png`);
  if(scenario==="D01"){
   const finding=analysis.findings.find(f=>f.rule_id==="REQ_REQUIRED_FIELD")!;
   expect(finding.contract_detail?.instance_pointer).toBe("/currency");
   expect(finding.contract_detail?.schema_pointer).toBe("/components/schemas/Input/required/2");
   await expect(page.getByText("not applicable",{exact:true})).toBeVisible();
   expect(analysis.findings.some(f=>f.rule_id==="WORKFLOW_EXPECTED_BUT_NOT_OBSERVED")).toBeFalsy();
   await page.locator(`[data-finding-id="${finding.id}"]`).click();
   for(const [label,ids,suffix] of [["Inspect observation",finding.observation_evidence_ids,"request"],
                                  ["Inspect expectation",finding.expectation_evidence_ids,"contract"]] as const){
    if(!ids?.length)throw new Error("Finding omitted its required evidence references");
    const fetched=page.waitForResponse(r=>r.url().includes("/evidence?"));
    await page.getByRole("button",{name:label,exact:true}).click();
    const evidenceResponse=await fetched;expect(evidenceResponse.ok()).toBeTruthy();
    const evidence=(await evidenceResponse.json()).data.evidence;
    expect(evidence.map((item:{reference:{evidence_id:string}})=>item.reference.evidence_id).sort()).toEqual([...ids].sort());
    const inspector=page.getByRole("region",{name:"Evidence inspector"});
    for(const item of evidence){
     expect(ids).toContain(item.reference.evidence_id);
     expect(analysis.evidence.find(ref=>ref.evidence_id===item.reference.evidence_id)).toEqual(item.reference);
     await expect(inspector.locator(`[data-evidence-id="${item.reference.evidence_id}"] pre`)).toHaveText(JSON.stringify(item.excerpt,null,2));
    }
    await capture(page,`d01-executed-${suffix}-evidence.png`);
   }
  }else{
   expect(analysis.findings.filter(f=>f.category==="contract_violation")).toHaveLength(0);
   expect(analysis.workflow.every(step=>step.status==="observed")).toBeTruthy();
   await expect(page.getByText("No violations detected in supported checks",{exact:true})).toBeVisible();
   // Select an actual Inventory request from the accessible event list.
   const inventory=analysis.graph.nodes.find(n=>n.service==="inventory"&&n.label.includes("request"))!;
   expect(inventory).toBeTruthy();
   await page.locator(".event-list>summary").focus();
   await page.keyboard.press("Enter");
   const row=page.locator(".event-list button").filter({hasText:inventory.label});
   const fetched=page.waitForResponse(r=>r.url().includes("/evidence?"));
   await row.focus();await page.keyboard.press("Enter");
   const evidenceResponse=await fetched;expect(evidenceResponse.ok()).toBeTruthy();
   const evidence=(await evidenceResponse.json()).data.evidence;
   expect(evidence.map((item:{reference:{evidence_id:string}})=>item.reference.evidence_id).sort()).toEqual([...inventory.evidence_ids].sort());
   for(const item of evidence){
    expect(analysis.evidence.find(ref=>ref.evidence_id===item.reference.evidence_id)).toEqual(item.reference);
    await expect(page.getByRole("region",{name:"Evidence inspector"}).locator(`[data-evidence-id="${item.reference.evidence_id}"] pre`)).toHaveText(JSON.stringify(item.excerpt,null,2));
   }
   await expect(page.getByRole("region",{name:"Evidence inspector"})).toContainText("SKU-DEMO-1");
   await capture(page,"d02-executed-inventory-evidence.png");
  }
  expect(errors).toEqual([]);
  await writeFile(resolve(`../artifacts/t06-browser/${scenario}-browser.json`),JSON.stringify({scenario,browser:browser.version(),
   execution_directory:index.directory,case:analysis.investigation_id,revision:analysis.revision,analysis_id:analysis.analysis_id,
   parity:true,graph_nodes:analysis.graph.nodes.length,graph_edges:analysis.graph.edges.length},null,2));
 });
}
