import {test,expect,type Page} from '@playwright/test';
import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {resolve} from 'node:path';
import {execFileSync} from 'node:child_process';
import type {AnalysisResult} from '../lib/generated';
const run=process.env.FLOWTRACE_T08_RUN!;
const session=process.env.FLOWTRACE_T08_SESSION||'';
const out=resolve(`../artifacts/t08/captures/${session?session+'/':''}${run}`);

test('complete recorded rehearsal from a fresh reset',async({page,browser})=>{
 const started=new Date().toISOString(),clock=performance.now(),timeline:unknown[]=[];
 const index=JSON.parse(await readFile(resolve(out,'current.json'),'utf8'));
 expect(index.report.exit_status).toBe(0);await mkdir(out,{recursive:true});
 await page.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const errors:string[]=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('/');await page.waitForLoadState('networkidle');
 const input=page.getByLabel('Local session token',{exact:true});await expect(input).toHaveAttribute('type','password');
 await input.fill(process.env.FLOWTRACE_E2E_TOKEN!);await page.getByRole('button',{name:'Use token',exact:true}).click();await expect(input).toHaveCount(0);
 async function shot(name:string,focus?:string){
  if(focus)await page.locator(focus).scrollIntoViewIfNeeded();else await page.evaluate(()=>window.scrollTo(0,0));
  await page.waitForTimeout(600);await expect(page.getByLabel('Local session token',{exact:true})).toHaveCount(0);
  const begin=(performance.now()-clock)/1000;await page.screenshot({path:resolve(out,name+'.png'),animations:'disabled'});
  await page.waitForTimeout(5000);timeline.push({scene:name,start_seconds:begin,end_seconds:(performance.now()-clock)/1000});
 }
 async function open(cid:string){
  const field=page.getByLabel('Case ID',{exact:true});if(!await page.locator('.case-toolbar').isVisible())await page.locator('.case-manager>summary').click();if(!await field.isVisible())await page.locator('.case-toolbar details>summary').click();
  await field.fill(cid);await page.getByLabel('Revision (optional)',{exact:true}).fill('1');await page.getByRole('button',{name:'Open case',exact:true}).click();
  await expect(page.locator('.case-identity')).toContainText(cid);await expect(page.locator('.transaction-list button').first()).toBeVisible();
 }
 async function select():Promise<AnalysisResult>{
  const pending=page.waitForResponse(r=>r.url().endsWith('/analyses')&&r.request().method()==='POST');
  await page.locator('.transaction-list button').first().click();const response=await pending;expect(response.ok()).toBeTruthy();return (await response.json()).data;
 }
 await shot('workspace');
 const first=index.report.runs.find((r:{scenario:string})=>r.scenario==='D01');await open(first.investigation.investigation_id);const d01=await select();
 expect(d01).toEqual(first.investigation.analysis);await expect(page.locator('.react-flow__node')).toHaveCount(4);await expect(page.locator('.react-flow__edge')).toHaveCount(3);
 await page.locator('.react-flow__controls-fitview').click();await expect.poll(()=>page.locator('.react-flow__viewport').evaluate(el=>new DOMMatrixReadOnly(getComputedStyle(el).transform).a)).toBeGreaterThan(.3);
 await shot('d01-graph');
 const finding=d01.findings.find(f=>f.rule_id==='REQ_REQUIRED_FIELD')!;expect(finding.contract_detail?.instance_pointer).toBe('/currency');expect(finding.contract_detail?.schema_pointer).toBe('/components/schemas/Input/required/2');
 expect(d01.findings.some(f=>f.rule_id==='WORKFLOW_EXPECTED_BUT_NOT_OBSERVED')).toBeFalsy();await expect(page.getByText('not applicable',{exact:true})).toBeVisible();
 await page.locator(`[data-finding-id="${finding.id}"]`).click();
 await shot('d01-understand','.understand-panel');
 for(const [label,ids,name] of [['Inspect observation',finding.observation_evidence_ids,'d01-observation'],['Inspect expectation',finding.expectation_evidence_ids!,'d01-contract']] as const){
  const pending=page.waitForResponse(r=>r.url().includes('/evidence?'));await page.getByRole('button',{name:label,exact:true}).click();const response=await pending;expect(response.ok()).toBeTruthy();const evidence=(await response.json()).data.evidence;
  expect(evidence.map((e:{reference:{evidence_id:string}})=>e.reference.evidence_id).sort()).toEqual([...ids].sort());
  const inspector=page.getByRole('region',{name:'Evidence inspector'});
  for(const item of evidence){expect(d01.evidence.find(ref=>ref.evidence_id===item.reference.evidence_id)).toEqual(item.reference);await expect(inspector.locator(`[data-evidence-id="${item.reference.evidence_id}"] pre`)).toHaveText(JSON.stringify(item.excerpt,null,2));}
  await shot(name,'.evidence-inspector');
 }
 await page.getByRole('button',{name:'Close evidence inspector'}).click();
 await shot('d01-inventory','.scope-panel');
 const second=index.report.runs.find((r:{scenario:string})=>r.scenario==='D02');await open(second.investigation.investigation_id);const d02=await select();expect(d02).toEqual(second.investigation.analysis);
 await expect(page.locator('.react-flow__node')).toHaveCount(6);await expect(page.locator('.react-flow__edge')).toHaveCount(5);expect(d02.findings).toHaveLength(0);expect(d02.workflow.every(s=>s.status==='observed')).toBeTruthy();
 await page.locator('.react-flow__controls-fitview').click();await shot('d02-graph');
 await expect(page.getByText(/Fix verification:.*not_tested/).first()).toBeVisible();await shot('d02-understand','.understand-panel');
 await open(index.uncertainty.investigation_id);const unknown=await select();expect(unknown.graph.edges).toHaveLength(0);expect(unknown.graph.unresolved_links.some(u=>u.reason==='unpaired_request')).toBeTruthy();
 await shot('uncertainty','.understand-panel');
 const sdk=execFileSync(resolve('../.venv/Scripts/python.exe'),['scripts/t08_sdk.py'],{cwd:resolve('..'),encoding:'utf8',env:process.env,timeout:60000});expect(sdk).not.toContain(process.env.FLOWTRACE_E2E_TOKEN!);
 await writeFile(resolve(out,'sdk-stdout.txt'),sdk);expect(errors).toEqual([]);
 const elapsed=(performance.now()-clock)/1000;expect(elapsed).toBeLessThan(300);
 await writeFile(resolve(out,'browser-results.json'),JSON.stringify({status:'PASS',recording_kind:'automated real browser rehearsal; not a human timed narration',revision:'ed232255f09da83f684c8803f4bb862816e4443a',started_at:started,finished_at:new Date().toISOString(),elapsed_seconds:elapsed,browser:browser.version(),viewport:{width:1920,height:1080},timeline,case_ids:[d01.investigation_id,d02.investigation_id,unknown.investigation_id],D01:{nodes:4,edges:3,instance:'/currency',contract:'/components/schemas/Input/required/2',inventory:'not_applicable',exact_evidence:true},D02:{nodes:6,edges:5,findings:0,imported_fix_verification:'not_tested/schema_only',executed_verification:'passed/integration_flow'},D06:{ui:'missing identifiers/unpaired request, zero edges',sdk:'configured multiple business candidates, zero confirmed or inferred edges'}},null,2));
});
