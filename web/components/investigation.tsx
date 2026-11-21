"use client";
import { Icon } from "./icon";
import { pointerLabel } from "../lib/evidence-format";
import dynamic from "next/dynamic";
import type { AnalysisResult, EvidenceSelection } from "../lib/transport";
const FlowGraph=dynamic(()=>import("./flow-graph").then(m=>m.FlowGraph),{ssr:false,loading:()=> <p role="status">Loading graph controls…</p>});
const statusText={issues_detected:"Issues detected",no_issues_in_supported_checks:"No violations detected in supported checks",insufficient_evidence:"Insufficient evidence"};
const certaintyText={verified_fact:"Verified fact",inferred_hypothesis:"Inferred hypothesis",unknown:"Unknown"};
export function Investigation({result,findingId,onFinding,onInspect}:{result:AnalysisResult;findingId:string|null;onFinding:(id:string)=>void;onInspect:(selection:EvidenceSelection)=>void}){
  const selected=result.findings.find(f=>f.id===findingId);
  return <div className="analysis-layout">
    <section className="trace-panel" aria-label="Transaction investigation">
      <div className="section-heading"><div><h2><Icon name="flow"/>Transaction flow</h2><p className="mono transaction-value">{result.selector.identifier_value}</p></div><span className={`badge ${result.outcome==="issues_detected"?"danger":"warning"}`}>{statusText[result.outcome]}</span></div>
      <p className="hint">{result.selector.identifier_namespace} · {result.selector.environment||"Unspecified environment"} · Revision {result.revision} · Partial coverage</p>
      <FlowGraph result={result} onInspect={onInspect}/>
      <p className="graph-legend"><span><i className="legend-confirmed"/>Confirmed relationship</span><span><i className="legend-inferred"/>Inferred association</span><span>Only observed events appear. Position is not causality.</span></p>
      <details className="event-list"><summary>Event list · {result.graph.nodes.length} observed events</summary>
        <ul>{result.graph.nodes.map(node=><li key={node.id}><button onClick={()=>onInspect({role:"Observed evidence",label:node.label,ids:node.evidence_ids})} data-node-id={node.id}><strong>{node.service||"Unbound service"}</strong><span>{node.label}</span><small>{node.timestamp||"Timestamp unavailable"} · {node.lane}</small></button></li>)}</ul>
      </details>
      <details><summary>Relationships and unresolved links</summary>
        {result.graph.edges.length===0&&<p className="muted">No supported relationships were established.</p>}
        {result.graph.edges.map(edge=><div className="relation" key={edge.id}><button onClick={()=>onInspect({role:"Relationship evidence",label:`${edge.certainty}: ${edge.reason_code}`,ids:edge.supporting_evidence_ids})}>{edge.relation.replaceAll("_"," ")} · {edge.certainty}</button><p className="mono hint">{edge.source} · {edge.target}</p><p>{edge.reason_code}</p>{edge.assumptions?.map(item=><p key={item} className="warning">{item}</p>)}</div>)}
        {result.graph.unresolved_links.map((link,i)=><div className="relation" key={i}><p className="warning">Unresolved: {link.reason}</p><button onClick={()=>onInspect({role:"Relationship evidence",label:link.reason,ids:link.evidence_ids})}>Inspect unresolved link {i+1}</button></div>)}
      </details>
    </section>
    <div className="reasoning-grid">
      <section className="findings-panel" aria-labelledby="findings-title"><div className="section-heading"><h2 id="findings-title"><Icon name="alert"/>Findings</h2><span className="muted">{result.findings.length} reported</span></div>
        {result.findings.length===0?<p>No findings returned. Review the coverage and limitations before drawing a conclusion.</p>:<ul className="findings-list">{result.findings.map(finding=><li key={finding.id}><button className={finding.id===findingId?"finding selected":"finding"} aria-pressed={finding.id===findingId} data-finding-id={finding.id} onClick={()=>onFinding(finding.id)}>
          <span className={`badge ${finding.epistemic_status==="unknown"?"warning":finding.epistemic_status==="inferred_hypothesis"?"inferred":""}`}>{certaintyText[finding.epistemic_status]}</span>
          <strong>{finding.description}</strong><span className="finding-meta"><span>{finding.category.replaceAll("_"," ")}</span><code>{finding.rule_id}</code></span>
        </button></li>)}</ul>}
      </section>
      <section className="understand-panel" aria-labelledby="understand-title"><div className="section-heading"><h2 id="understand-title"><Icon name="understand"/>Understand It</h2><span className="badge">Technical</span></div>
        <p className="muted">Deterministic explanation from the Investigation Engine.</p>
        <details className="analysis-summary" open={!selected}><summary>Transaction summary</summary><div className="explanation">{result.technical_explanation.slice(0,3).map(line=><p key={line}>{line}</p>)}</div></details>
        {selected?<article className="finding-detail" data-testid="finding-detail">
          <h3 className="detail-title">What differs</h3><p>{selected.description}</p><p><span className="badge">{certaintyText[selected.epistemic_status]}</span></p>
          <div className="comparison"><div><h4>Observed</h4><p>{selected.contract_detail?.observed.description||"Inspect the cited source observations."}</p><button onClick={()=>onInspect({role:"Observed evidence",label:selected.description,ids:selected.observation_evidence_ids})}><Icon name="inspect"/>Inspect observation</button></div>
          <div><h4>Expected</h4><p>{selected.contract_detail?.expected.description||(selected.expectation_evidence_ids?.length?"Expectation references supplied by the engine.":"No applicable expectation established for this finding.")}</p><button onClick={()=>onInspect({role:"Referenced evidence",label:selected.description,ids:selected.expectation_evidence_ids||[]})}><Icon name="file"/>Inspect expectation</button></div></div>
          {selected.contract_detail&&<dl className="finding-pointers"><dt>Contract rule</dt><dd className="mono">{selected.contract_detail.keyword}</dd><dt>Instance pointer</dt><dd className="mono">{pointerLabel(selected.contract_detail.instance_pointer)}</dd><dt>Schema pointer</dt><dd className="mono">{selected.contract_detail.schema_pointer}</dd></dl>}
          <p className="verification">Fix verification: <strong>{selected.verification?.status||"not_tested"}</strong> · Scope: {selected.verification?.scope||"schema_only"}</p>
          {selected.contract_detail?.next_steps?.map(item=><p key={item}>{item}</p>)}
          <details><summary>Finding identity and uncertainty</summary><code>{selected.id}</code>{selected.contract_detail?.uncertainty?.map(item=><p key={item}>{item}</p>)}</details>
        </article>:<p className="empty-inline">Select a finding to compare its observation with the expectation and inspect both sources.</p>}
        <h3>Investigate next</h3>{result.technical_explanation.filter(line=>line.startsWith("Next evidence:")).map(line=><p key={line}>{line}</p>)}
        {!selected&&<p className="verification">Fix verification: <strong>not_tested</strong>. Imported evidence does not verify a correction.</p>}
        <details><summary>Full engine explanation</summary>{result.technical_explanation.map((line,i)=><p className="engine-line" key={i}>{line}</p>)}</details>
      </section>
    </div>
    <section className="scope-panel" aria-label="Workflow and coverage">
      <h2><Icon name="shield"/>Scope & uncertainty</h2><p className="warning">Coverage is partial. A missing observation does not prove that a service failed or was never called.</p>
      <details open={result.workflow.length>0}><summary>Declared workflow applicability</summary>{result.workflow.length===0?<p>No workflow declaration was selected.</p>:<ul className="workflow-list">{result.workflow.map(step=><li key={step.step_id}><div><strong>Step {step.step_id}</strong> <span className="badge">{step.status.replaceAll("_"," ")}</span><p>{step.reason}</p></div><button onClick={()=>onInspect({role:"Referenced evidence",label:`Workflow step ${step.step_id}: ${step.status}`,ids:step.evidence_ids})}>Inspect step {step.step_id}</button></li>)}</ul>}</details>
      <details><summary>Checks by event</summary>{result.coverage.map(row=><div className="coverage-row" key={row.event_id}><code>{row.event_id}</code>{row.checks.map((check,i)=><div key={i}><span className="badge">{check.status.replaceAll("_"," ")}</span><p>{check.reason}</p><p className="hint">Scope: {check.scope}</p><button onClick={()=>onInspect({role:"Referenced evidence",label:`Coverage: ${check.reason}`,ids:check.evidence_ids})}>Inspect check evidence</button></div>)}</div>)}</details>
      <details><summary>Analysis limitations & identity</summary><ul className="plain-list">{result.limitations?.map(item=><li key={item}>{item}</li>)}</ul><dl><dt>Analysis</dt><dd className="mono">{result.analysis_id}</dd><dt>Engine version</dt><dd>{result.engine_version}</dd><dt>Case / revision</dt><dd className="mono">{result.investigation_id} / {result.revision}</dd></dl></details>
    </section>
  </div>;
}
