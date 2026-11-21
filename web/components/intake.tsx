"use client";
import { useState } from "react";
import { Icon } from "./icon";
import type { CaseData, ImportManifest } from "../lib/transport";
import type { FileEntry } from "../lib/generated";
type Upload = { id: string; file: File; kind: FileEntry["kind"]; service: string; environment: string; api_version: string; redact: string };
export function Intake({ data, disabled, onImport }: { data: CaseData; disabled: boolean; onImport: (manifest: ImportManifest, files: {id:string;file:File}[]) => Promise<void> }) {
  const [uploads,setUploads]=useState<Upload[]>([]);
  const [error,setError]=useState("");
  const [selections,setSelections]=useState<Record<string,string>>({});
  function change(index:number, patch:Partial<Upload>) { setUploads(rows=>rows.map((row,i)=>i===index?{...row,...patch}:row)); }
  async function submit(event:React.FormEvent) {
    event.preventDefault();setError("");
    if(uploads.length>20 || uploads.reduce((n,row)=>n+row.file.size,0)>10*1024*1024){setError("Use at most 20 files and 10 MiB per import.");return;}
    const selected=Object.values(selections).filter(Boolean).map(id=>data.sources.find(source=>source.id===id)!);
    const manifest:ImportManifest={schema_version:"1.0",mapping_profile:"flowtrace-v1",base_revision:data.revision,
      files:uploads.map(row=>({upload_id:row.id,kind:row.kind,service:row.service||null,environment:row.environment||null,api_version:row.api_version||null,redact_pointers:row.redact.split(/\r?\n/).map(s=>s.trim()).filter(Boolean)})),
      contract_selections:selected.map(source=>({service:source.service!,environment:source.environment!,api_version:source.api_version!,source_id:source.id,upload_id:null}))};
    await onImport(manifest,uploads);
  }
  const groups=new Map<string,CaseData["sources"]>();
  for(const source of data.sources.filter(s=>s.kind==="openapi_json")){
    const key=JSON.stringify([source.service,source.environment,source.api_version]);groups.set(key,[...(groups.get(key)||[]),source]);
  }
  return <details className="intake-panel" open={data.sources.length===0}>
    <summary><span><Icon name="upload"/>Import evidence</span><span className="muted">JSON / JSONL / OpenAPI</span></summary>
    <form onSubmit={submit} className="stack">
      <p className="muted">Declare each file’s type and service binding. Contracts require a service, environment and API version. Logs use the <code>flowtrace-v1</code> mapping.</p>
      <label className="file-picker">Evidence files<input type="file" multiple accept=".json,.jsonl,application/json" disabled={disabled} onChange={event=>{
        setError("");setUploads(Array.from(event.target.files||[]).map((file,i)=>({id:`upload_${i}`,file,kind:file.name.endsWith(".jsonl")?"events_jsonl":"events_json",service:"",environment:"",api_version:"",redact:""})));
      }}/></label>
      <p className="hint">20 files · 10 MiB total · JSON OpenAPI 3.0/3.1 · No URLs or archives. Redaction occurs in the backend before storage.</p>
      {uploads.map((row,i)=><fieldset className="upload-row" key={row.id} aria-label={row.file.name}>
        <legend>{row.file.name}</legend>
        <div className="binding-grid">
          <label>File type<select value={row.kind} disabled={disabled} onChange={event=>change(i,{kind:event.target.value as Upload["kind"]})}>
            <option value="events_json">JSON event array</option><option value="events_jsonl">JSONL events</option><option value="openapi_json">OpenAPI JSON</option><option value="workflow_json">Workflow JSON</option><option value="http_example_json">HTTP example JSON</option>
          </select></label>
          <label>Service<input maxLength={100} required={row.kind==="openapi_json"} value={row.service} disabled={disabled} onChange={e=>change(i,{service:e.target.value})}/></label>
          <label>Environment<input maxLength={100} required={row.kind==="openapi_json"} value={row.environment} disabled={disabled} onChange={e=>change(i,{environment:e.target.value})}/></label>
          <label>API version<input maxLength={100} required={row.kind==="openapi_json"} value={row.api_version} disabled={disabled} onChange={e=>change(i,{api_version:e.target.value})}/></label>
        </div>
        <details><summary>Additional redaction pointers</summary><label>JSON pointers, one per line<textarea value={row.redact} disabled={disabled} onChange={e=>change(i,{redact:e.target.value})} placeholder="/private_field"/></label></details>
      </fieldset>)}
      {groups.size>0&&<details><summary>Contract selection for the next revision</summary><p className="muted">Keep current selections, or explicitly choose a stored contract for a binding. Conflicting expectations remain unresolved until selected.</p>
        {[...groups].map(([key,sources])=><label key={key}>{sources[0].service} / {sources[0].environment} / {sources[0].api_version}
          <select value={selections[key]||""} disabled={disabled} onChange={e=>setSelections({...selections,[key]:e.target.value})}><option value="">Keep current selection</option>{sources.map(source=><option key={source.id} value={source.id}>{source.display_name} · {source.id.slice(0,8)}</option>)}</select>
        </label>)}
      </details>}
      {error&&<p role="alert" className="error">{error}</p>}
      <div className="flex gap-3 items-center flex-wrap"><button className="primary" disabled={disabled||(!uploads.length&&!Object.values(selections).some(Boolean))}><Icon name="upload"/>Import into revision {data.revision}</button><span className="hint">The backend preserves earlier revisions.</span></div>
      <details><summary>Supported event mapping</summary><p className="muted">Each record is an event object: event_type, direction, timestamp, trace_id, span_id, parent_span_id, request_id, parent_request_id, attempt and http. Supply service/environment/version as file bindings. A captured body uses state, media_type and value; not_captured has no value. Arbitrary log formats are not automatically mapped.</p><pre>{JSON.stringify({event_type:"request",direction:"request",trace_id:"your-trace",request_id:"your-request",http:{method:"POST",path:"/your-operation",request:{body:{state:"present",media_type:"application/json",value:{}}}}},null,2)}</pre></details>
    </form>
  </details>;
}
