"use client";
import { useEffect, useState } from "react";
import { Icon } from "./icon";
import { useWorkspace } from "../lib/use-workspace";
import { Intake } from "./intake";
import { Investigation } from "./investigation";
import { EvidenceInspector } from "./evidence-inspector";
export function Workspace(){
  const state=useWorkspace(); const [tokenInput,setTokenInput]=useState(""); const [name,setName]=useState(""); const [caseId,setCaseId]=useState(""); const [revision,setRevision]=useState("");
  const data=state.currentCase;
  const [copyFeedback,setCopyFeedback]=useState<{id:string;text:string;failed?:boolean}|null>(null);
  useEffect(()=>setCopyFeedback(null),[state.token,data?.id]);
  async function copyCaseId() {
    if(!data)return;
    const id=data.id;
    try { await navigator.clipboard.writeText(id);setCopyFeedback({id,text:"Case ID copied"}); }
    catch {setCopyFeedback({id,text:"Copy unavailable. Select the case ID to copy it manually.",failed:true});}
  }
  return <div className="app-shell">
    <a href="#workspace" className="skip-link">Skip to investigation</a>
    <header className="app-header"><a href="/" className="brand" aria-label="FlowTrace home"><span className="brand-mark"><Icon name="flow"/></span><span>FlowTrace<span className="brand-ai"> AI</span></span></a><p>Trace it. Understand it. Fix it.</p>
    <div className="session-bar">
      {state.token?<><span className="session-indicator"><Icon name="shield"/>Token in memory</span><button onClick={()=>state.session("")}>Clear session</button></>:<form onSubmit={e=>{e.preventDefault();state.session(tokenInput);setTokenInput("");}}><label>Local session token<input type="password" aria-describedby="session-hint" autoComplete="off" minLength={32} maxLength={512} required value={tokenInput} onChange={e=>setTokenInput(e.target.value)}/></label><button className="primary">Use token</button><p className="hint" id="session-hint">Paste the token from your local backend. Reloading clears it.</p></form>}
    </div>
    </header>
    <main id="workspace" tabIndex={-1}>
      <details className="case-manager" open={!data}><summary><span><Icon name="folder"/>Investigations</span><span className="hint">{data?"Create, open or switch cases":"Create a case or reopen saved evidence"}</span></summary>
      <section className="case-toolbar" aria-label="Case controls"><form onSubmit={e=>{e.preventDefault();void state.createCase(name);}}><label>New investigation<input required maxLength={200} value={name} onChange={e=>setName(e.target.value)} placeholder="Name this investigation" disabled={!state.token||!!state.busy}/></label><button disabled={!state.token||!!state.busy}>Create case</button></form>
        <details><summary>Open an existing case</summary><form onSubmit={e=>{e.preventDefault();void state.openCase(caseId,revision===""?undefined:Number(revision));}}><label>Case ID<input required pattern="[a-f0-9]{32}" value={caseId} onChange={e=>setCaseId(e.target.value)} disabled={!state.token||!!state.busy}/></label><label>Revision (optional)<input type="number" min={0} step={1} value={revision} onChange={e=>setRevision(e.target.value)} disabled={!state.token||!!state.busy}/></label><button disabled={!state.token||!!state.busy}>Open case</button></form></details>
        {state.sessionCases.length>0&&<label>This session<select value={data?.id||""} disabled={!!state.busy} onChange={e=>{if(e.target.value)void state.openCase(e.target.value);}}><option value="">Choose a case</option>{state.sessionCases.map(item=><option key={item.id} value={item.id}>{item.name}</option>)}</select></label>}
      </section></details>
      <div aria-live="polite" className="status-line">{state.busy||state.notice}</div>
      {state.error&&<div className="error global-error" role="alert">{state.error}</div>}
      {state.recovery&&<p className="recovery"><button onClick={()=>void state.openCase(state.recovery!.id,state.recovery!.revision)}>Retry case load</button> <code>{state.recovery.id}</code></p>}
      {!data?<section className="welcome"><h1>Follow the evidence.</h1><p>Create an investigation and import the observations and contracts behind an API failure.</p><ol><li><strong>Trace it</strong><span>Select a transaction and inspect its observed relationships.</span></li><li><strong>Understand it</strong><span>Compare findings with their exact source evidence.</span></li><li><strong>Fix it</strong><span>Use the cited constraints to plan a separate controlled test.</span></li></ol><p className="muted">No AI account required. No requests are sent to your services.</p></section>:<>
        <section className="case-heading"><div><h1>{data.name}</h1><div className="case-identity"><span className="badge">Revision {data.revision}</span><span className="mono">Case {data.id}</span><button className="icon-button" aria-label="Copy case ID" title="Copy case ID" onClick={()=>void copyCaseId()}><Icon name="copy"/></button></div><p className="copy-feedback" role="status">{copyFeedback?.id===data.id?copyFeedback.text:""}</p>{copyFeedback?.id===data.id&&copyFeedback.failed&&<label className="manual-copy">Case ID for manual copy<input readOnly autoFocus value={data.id} onFocus={e=>e.currentTarget.select()} onClick={e=>e.currentTarget.select()}/></label>}</div><button disabled={!!state.busy} onClick={()=>void state.openCase(data.id)}><Icon name="refresh"/>Refresh case</button></section>
        <Intake key={`${data.id}:${data.revision}`} data={data} disabled={!!state.busy} onImport={state.importFiles}/>
        {state.importResult&&<div className="import-result" role="status">Import: {state.importResult.accepted} accepted · {state.importResult.rejected} rejected · Revision {state.importResult.revision}{state.importResult.idempotent?" · Identical import":""}</div>}
        <div className="workspace-grid">
          <aside className="catalog-rail" aria-label="Investigation catalogs">
            <section><h2><Icon name="flow"/>Transactions</h2><p className="hint">Choose an identifier group. Membership does not prove causality.</p>
              {!data.transactions.transactions.length&&<p className="empty-inline">No transactions yet. Import event observations to populate this list.</p>}
              <ul className="transaction-list">{data.transactions.transactions.map((entry,i)=><li key={JSON.stringify(entry.selector)}><button disabled={!!state.busy} aria-pressed={JSON.stringify(state.transaction?.selector)===JSON.stringify(entry.selector)} onClick={()=>void state.analyze(entry)} data-transaction-index={i}>
                <span className="hint">{entry.selector.identifier_namespace} · {entry.selector.environment||"Unspecified"}</span><strong className="mono">{entry.selector.identifier_value}</strong><span>{entry.event_ids.length} source records{entry.ambiguous?" · Ambiguous":""}</span>{entry.reasons.map(reason=><small className="warning" key={reason}>{reason}</small>)}
              </button></li>)}</ul>
              {data.transactions.next_cursor&&<button disabled={state.paging||!!state.busy} onClick={()=>void state.more("transactions")}>Load more transactions</button>}
              <p className="hint">{data.transactions.unassigned_count} unassigned · {data.transactions.excluded_example_count} examples excluded</p>
            </section>
            <section><h2><Icon name="file"/>Operations</h2><p className="hint">Imported contract catalog · {data.operation_count} operations</p>
              {!data.operations.operations.length&&<p className="empty-inline">No operations. Import a bound OpenAPI contract.</p>}
              <ul className="operation-list">{data.operations.operations.map(operation=><li key={operation.id}><button disabled={!!state.busy} onClick={()=>void state.inspect({role:"Contract expectation",label:`${operation.method} ${operation.path_template} · ${operation.service}`,ids:[operation.source_evidence.evidence_id]})}><span className="hint">{operation.service} · {operation.environment} · {operation.api_version}</span><strong className="mono"><span className="method">{operation.method}</span> {operation.path_template}</strong><span className="hint">{operation.coverage.replaceAll("_"," ")}</span>{operation.unsupported_schema_keywords.map(keyword=><small className="warning" key={keyword}>Unsupported: {keyword}</small>)}</button></li>)}</ul>
              {data.operations.next_cursor&&<button disabled={state.paging||!!state.busy} onClick={()=>void state.more("operations")}>Load more operations</button>}
            </section>
          </aside>
          <div className="investigation-area">
            {state.analyzing?<section className="empty-state" role="status"><h2>Reconstructing the transaction…</h2><p>Loading findings and source references for this selection.</p></section>:state.analysis?<Investigation result={state.analysis} findingId={state.findingId} onFinding={state.selectFinding} onInspect={state.inspect}/>:<section className="empty-state"><h2>Select a transaction</h2><p>The engine will reconstruct the observed flow and report what the evidence supports.</p><p className="muted">No analysis is displayed for this selection.</p></section>}
            <details className="source-inventory"><summary><span><Icon name="file"/>Source inventory & import diagnostics</span><span className="hint">{data.sources.length} files</span></summary>{data.sources.map(source=><article key={source.id}><h3>{source.display_name}</h3><p>{source.kind} · {source.service||"No service binding"} · {source.accepted} accepted / {source.rejected} rejected</p>{source.diagnostics.map((item,i)=><p className="warning" key={i}>{item.code} at {item.locator}</p>)}<dl className="hashes"><dt>Source ID</dt><dd>{source.id}</dd><dt>Original SHA-256</dt><dd>{source.original_sha256}</dd><dt>Sanitized SHA-256</dt><dd>{source.sanitized_sha256}</dd></dl></article>)}<h3>Revision contract selections</h3>{data.selections.map((selection,i)=><p key={i} className="mono">{selection.binding.join(" / ")}: {selection.source_id||"unresolved"} · {selection.mode}</p>)}{data.warnings.map(item=><p className="hint" key={item}>{item}</p>)}</details>
          </div>
          {state.evidenceSelection&&<EvidenceInspector data={data} selection={state.evidenceSelection} result={state.evidence} error={state.evidenceError} loading={state.inspecting} offset={state.evidenceOffset} onPage={offset=>void state.inspect(state.evidenceSelection!,offset)} onClose={state.closeEvidence}/>}
        </div>
      </>}
    </main>
    <footer>FlowTrace AI · Local evidence investigation · Imported observations remain unverified sources.</footer>
  </div>;
}
