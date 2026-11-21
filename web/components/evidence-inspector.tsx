"use client";
import { Icon } from "./icon";
import { formatExcerpt, pointerLabel, sourceRole } from "../lib/evidence-format";
import { useEffect, useRef } from "react";
import type { CaseData, EvidenceResult, EvidenceSelection } from "../lib/transport";
export function EvidenceInspector({data,selection,result,error,loading,offset,onPage,onClose}:{data:CaseData;selection:EvidenceSelection;result:EvidenceResult|null;error:string;loading:boolean;offset:number;onPage:(offset:number)=>void;onClose:()=>void}) {
  const heading=useRef<HTMLHeadingElement>(null);
  useEffect(()=>{heading.current?.scrollIntoView({block:"nearest"}); heading.current?.focus({preventScroll:true});},[selection]);
  useEffect(()=>{if(loading){heading.current?.scrollIntoView({block:"nearest"});heading.current?.focus({preventScroll:true});}},[loading]);
  return <section className="evidence-inspector" aria-label="Evidence inspector" onKeyDown={e=>{if(e.key==="Escape")onClose();}}>
    <div className="section-heading"><div><h2 tabIndex={-1} ref={heading}><Icon name="inspect"/>Evidence inspector</h2><p className="muted">{selection.role} · Revision {data.revision}</p></div><button onClick={onClose} aria-label="Close evidence inspector"><Icon name="close"/>Close</button></div>
    <p className="selection-label">{selection.label}</p>
    <p className="hint mono">Case {data.id}</p>
    {loading&&<p role="status">Loading exact source references…</p>}
    {error&&<div role="alert" className="error"><h3>Evidence unavailable</h3><p>{error}</p><button onClick={()=>onPage(offset)}>Retry evidence</button></div>}
    {result?.evidence.map(item=>{
      const ref=item.reference;const source=data.sources.find(s=>s.id===ref.source_id);
      return <article key={ref.evidence_id} className="evidence-item" data-evidence-id={ref.evidence_id}>
        <h3>{source?.display_name||"Source file unavailable"}</h3><p className="source-role">{sourceRole(source?.kind)}</p><p><span className="badge">{ref.availability}</span> <span className="muted">{item.trust.replaceAll("_"," ")}</span></p>
        <dl><dt>Source locator</dt><dd className="mono" data-testid="source-locator">{pointerLabel(ref.locator)}</dd><dt>Original location</dt><dd className="mono">{item.origin.line?`Line ${item.origin.line} · `:""}{pointerLabel(item.origin.json_pointer)}</dd></dl>
        <pre tabIndex={0} aria-label={`${sourceRole(source?.kind)} excerpt`}>{formatExcerpt(item.excerpt)}</pre>
        {item.redacted_paths.length>0&&<p className="warning">Redacted fields remain unavailable for affected checks.</p>}
        <details><summary>Evidence identity and integrity</summary><dl className="hashes"><dt>Evidence ID</dt><dd>{ref.evidence_id}</dd><dt>Source ID</dt><dd>{ref.source_id}</dd><dt>Source SHA-256</dt><dd>{ref.source_sha256}</dd><dt>Excerpt SHA-256</dt><dd>{ref.excerpt_sha256}</dd><dt>Redaction pointers</dt><dd>{item.redacted_paths.join(", ")||"None recorded"}</dd></dl><p className="hint">Digests identify content; they do not prove authenticity or complete capture.</p></details>
      </article>;
    })}
    {selection.ids.length>50&&<div className="flex gap-2"><button disabled={offset===0||loading} onClick={()=>onPage(Math.max(0,offset-50))}>Previous references</button><button disabled={offset+50>=selection.ids.length||loading} onClick={()=>onPage(offset+50)}>More references</button></div>}
  </section>;
}
