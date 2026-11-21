"use client";
import { useEffect, useRef, useState } from "react";
import { request, jsonPost, errorText, ApiError } from "./api";
import { RequestGate } from "./request-gate";
import type { CaseData, AnalysisResult, TransactionEntry, EvidenceSelection, EvidenceResult, ImportManifest, ImportResult, OperationsPage, TransactionsPage } from "./transport";

export function useWorkspace() {
  const returnFocus = useRef<HTMLElement | null>(null);
  const [recovery, setRecovery] = useState<{id:string;revision?:number}|null>(null);
  const [token, setToken] = useState("");
  const [currentCase, setCase] = useState<CaseData | null>(null);
  const [sessionCases, setSessionCases] = useState<{ id: string; name: string }[]>([]);
  const [analysis, setAnalysis] = useState<AnalysisResult | null>(null);
  const [transaction, setTransaction] = useState<TransactionEntry | null>(null);
  const [findingId, setFindingId] = useState<string | null>(null);
  const [evidenceSelection, setEvidenceSelection] = useState<EvidenceSelection | null>(null);
  const [evidence, setEvidence] = useState<EvidenceResult | null>(null);
  const [evidenceOffset, setEvidenceOffset] = useState(0);
  const [evidenceError, setEvidenceError] = useState("");
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [busy, setBusy] = useState("");
  const [analyzing, setAnalyzing] = useState(false);
  const [inspecting, setInspecting] = useState(false);
  const [paging, setPaging] = useState(false);
  const [importResult, setImportResult] = useState<ImportResult | null>(null);
  const gates = useRef({ context: new RequestGate(), analysis: new RequestGate(), evidence: new RequestGate(), catalog: new RequestGate() });

  useEffect(() => () => { Object.values(gates.current).forEach(gate => gate.cancel()); }, []);
  function selectFinding(id:string) { clearEvidence(); setFindingId(id); }
  function closeEvidence() { clearEvidence(); if(returnFocus.current?.isConnected) returnFocus.current.focus(); }
  function clearEvidence() {
    gates.current.evidence.cancel(); setEvidence(null); setEvidenceSelection(null); setEvidenceError(""); setInspecting(false); setEvidenceOffset(0);
  }
  function clearAnalysis() {
    gates.current.analysis.cancel(); setAnalysis(null); setTransaction(null); setFindingId(null); setAnalyzing(false); clearEvidence();
  }
  function clearContext() {
    gates.current.context.cancel(); gates.current.catalog.cancel(); clearAnalysis(); setPaging(false); setError(""); setBusy(""); setImportResult(null); setRecovery(null);
  }
  function session(value: string) {
    clearContext(); setToken(value); setCase(null); setSessionCases([]); setNotice(value ? "Session token set in memory. Create or open a case to authenticate." : "Session cleared. Enter a token to continue.");
  }
  function remember(data: CaseData) {
    setCase(data);
    setSessionCases(previous => [...previous.filter(item => item.id !== data.id), { id: data.id, name: data.name }]);
  }
  async function openCase(id: string, revision?: number) {
    clearContext(); setCase(null); setNotice("Selection cleared while loading the requested case.");
    const job = gates.current.context.begin(); setBusy("Loading case");
    try {
      const data = await request<CaseData>(token, `/investigations/${encodeURIComponent(id)}${revision === undefined ? "" : `?revision=${revision}`}`, { signal: job.signal }, { id, revision });
      if (job.current()) { remember(data); setNotice("Choose a transaction to inspect this immutable revision."); }
    } catch (e) { if (job.current()) setError(errorText(e)); }
    finally { if (job.current()) setBusy(""); }
  }
  async function createCase(name: string) {
    clearContext(); setCase(null); const job = gates.current.context.begin(); setBusy("Creating case");
    let created: {id:string} | null = null;
    try {
      created = await request<{id:string}>(token, "/investigations", jsonPost({name}, job.signal));
      if(job.current()) { setSessionCases(previous=>[...previous,{id:created!.id,name}]); setRecovery({id:created.id,revision:0}); }
      const data = await request<CaseData>(token, `/investigations/${created.id}`, { signal: job.signal }, { id: created.id, revision: 0 });
      if (job.current()) { setRecovery(null); remember(data); setNotice("Case created. Import observations and their contracts to begin."); }
    } catch (e) { if (job.current()) { setError(errorText(e)); if(created) setNotice(`Case created: ${created.id}. Loading failed; retry the case load, not creation.`); } }
    finally { if (job.current()) setBusy(""); }
  }
  async function importFiles(manifest: ImportManifest, uploads: { id: string; file: File }[]) {
    if (!currentCase) return;
    const context = currentCase;
    clearContext(); const job = gates.current.context.begin(); setBusy("Importing evidence");
    setNotice("Previous selections cleared. Importing creates an immutable revision.");
    let saved: ImportResult | null = null;
    try {
      const form = new FormData(); form.set("manifest", JSON.stringify(manifest));
      uploads.forEach(upload => form.set(upload.id, upload.file));
      const result = await request<ImportResult>(token, `/investigations/${context.id}/imports`, { method: "POST", body: form, signal: job.signal }, {id:context.id});
      saved = result; if(job.current()) { setImportResult(result); setRecovery({id:context.id,revision:result.revision}); }
      const data = await request<CaseData>(token, `/investigations/${context.id}?revision=${result.revision}`, { signal: job.signal }, {id:context.id,revision:result.revision});
      if (job.current()) { setRecovery(null); remember(data); setImportResult(result); setNotice(result.idempotent ? "Identical import: the revision did not change." : "Import saved. Select a transaction in this revision."); }
    } catch (e) {
      if (job.current()) { setError(errorText(e)); setNotice(saved ? `Import saved as revision ${saved.revision}. Loading failed; retry the case load. The workspace still shows the earlier revision.` : e instanceof ApiError && e.code === "REVISION_CONFLICT" ? "Stale revision: use Refresh case. No previous analysis is displayed." : "Import not confirmed. Refresh the case before retrying if the connection failed."); }
    } finally { if (job.current()) setBusy(""); }
  }
  async function analyze(entry: TransactionEntry) {
    if (!currentCase) return;
    const context = currentCase; clearAnalysis(); setTransaction(entry); setError(""); setNotice("");
    const job = gates.current.analysis.begin(); setAnalyzing(true);
    try {
      const data = await request<AnalysisResult>(token, `/investigations/${context.id}/analyses`, jsonPost({revision:context.revision,selector:entry.selector},job.signal), {id:context.id,revision:context.revision});
      if (job.current()) setAnalysis(data);
    } catch (e) { if (job.current()) setError(errorText(e)); }
    finally { if (job.current()) setAnalyzing(false); }
  }
  async function inspect(selection: EvidenceSelection, offset = 0) {
    if (!currentCase) return;
    const context=currentCase; if(offset===0 && document.activeElement instanceof HTMLElement && !document.activeElement.closest(".evidence-inspector")) returnFocus.current=document.activeElement; clearEvidence(); setEvidenceSelection(selection); setEvidenceOffset(offset);
    if (!selection.ids.length) {setEvidenceError("No evidence reference is available for this assertion."); return;}
    const job=gates.current.evidence.begin(); setInspecting(true);
    const ids=[...new Set(selection.ids)].slice(offset,offset+50);
    const params=new URLSearchParams({revision:String(context.revision)}); ids.forEach(id=>params.append("evidence_ids",id));
    try {
      const data=await request<EvidenceResult>(token, `/investigations/${context.id}/evidence?${params}`, {signal:job.signal}, {id:context.id,revision:context.revision});
      if (data.evidence.length!==ids.length || data.evidence.some((item,index)=> item.reference.evidence_id!==ids[index] || item.reference.investigation_id!==context.id || item.reference.revision!==context.revision)) throw new ApiError("RESPONSE_MISMATCH");
      if(job.current())setEvidence(data);
    } catch(e) {if(job.current())setEvidenceError(errorText(e));}
    finally {if(job.current())setInspecting(false);}
  }
  async function more(kind: "operations" | "transactions") {
    if (!currentCase || !currentCase[kind].next_cursor) return;
    const context=currentCase; const job=gates.current.catalog.begin(); setPaging(true); setError("");
    const params=new URLSearchParams({revision:String(context.revision),cursor:context[kind].next_cursor!});
    try {
      if(kind==="operations") {
        const next=await request<OperationsPage>(token, `/investigations/${context.id}/operations?${params}`, {signal:job.signal}, {id:context.id,revision:context.revision});
        if(job.current())setCase({...context, operations:{...next,operations:[...context.operations.operations,...next.operations]}});
      } else {
        const next=await request<TransactionsPage>(token, `/investigations/${context.id}/transactions?${params}`, {signal:job.signal}, {id:context.id,revision:context.revision});
        if(job.current())setCase({...context, transactions:{...next,transactions:[...context.transactions.transactions,...next.transactions]}});
      }
    } catch(e) {if(job.current())setError(errorText(e));}
    finally {if(job.current())setPaging(false);}
  }
  return { token, session, currentCase, sessionCases, openCase, createCase, importFiles, analysis, transaction, analyze, findingId, selectFinding, closeEvidence, recovery, evidenceSelection, evidence, evidenceOffset, evidenceError, inspect, clearEvidence, error, notice, busy, analyzing, inspecting, paging, importResult, more };
}
