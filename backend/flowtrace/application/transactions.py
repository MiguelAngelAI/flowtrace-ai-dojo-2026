"""Read-only transaction analysis of one immutable T02 revision. No REST additions."""
import re
from flowtrace.adapters.evidence import canonical
from flowtrace.application.analyze import analyze_operation
from flowtrace.application.intake import reference, binding, PersistedDocument
from flowtrace.domain.intake import StoredEvent, IntakeError, Workflow
from flowtrace.domain.models import Coverage
from flowtrace.domain.correlation import identity, select, catalog, reconstruct, mermaid, instant
from flowtrace.domain.transactions import (
    AnalysisResult, CorrelationConfig, TransactionSelector, ReasoningFinding, WorkflowState, EventCoverage,
)


def route_matches(path, template):
    parts=re.split(r"(\{[^{}]+\})",template)
    return bool(re.fullmatch("".join("[^/]+" if p.startswith("{") and p.endswith("}") else re.escape(p) for p in parts),path))


class TransactionService:
    def __init__(self, intake):
        self.intake=intake

    def events(self,case_id,revision):
        return [StoredEvent.model_validate_json(canonical(e)) for e in self.intake.events(case_id,revision)]

    def catalog(self,case_id,revision,config=CorrelationConfig()):
        return catalog(self.events(case_id,revision),case_id,revision,config)

    def analyze(self,case_id,revision,selector:TransactionSelector,config=CorrelationConfig()):
        all_events=self.events(case_id,revision)
        scoped=[e for e in all_events if e.environment==selector.environment]
        if selector.start or selector.end:
            scoped=[e for e in scoped if e.timestamp and (not selector.start or instant(e.timestamp)>=instant(selector.start)) and
                (not selector.end or instant(e.timestamp)<=instant(selector.end))]
        scope_graph=reconstruct(scoped,config)
        events=select(scoped,selector,config,scope_graph)
        if not events:raise IntakeError("NOT_FOUND",404)
        if len(events)>200:raise IntakeError("LIMIT_EXCEEDED",413)
        graph=reconstruct(events,config)
        chosen_ids={e.id for e in events}
        # Retain contradictory witnesses as unresolved evidence, not transaction members.
        relevant=[u for u in scope_graph.unresolved_links if chosen_ids.intersection(u.event_ids) and
            any(word in u.reason for word in ("conflict","ambiguous","reused","cyclic")) and
            not (u.reason=="ambiguous_reused_trace" and selector.identifier_namespace!="trace_id")]
        unresolved={identity(u.model_dump(mode="json")):u for u in (*graph.unresolved_links,*relevant)}
        graph=graph.model_copy(update={"unresolved_links":tuple(unresolved[k] for k in sorted(unresolved))})
        # A narrower view must not reinstate an edge contested by an excluded witness.
        node_events={n.id:set(n.event_ids) for n in graph.nodes}
        pair_reasons={"conflicting_pair_identifiers","ambiguous_request_response","reused_span_identity"}
        parent_reasons={"ambiguous_or_missing_parent","reused_parent_identity","reused_span_identity",
            "cyclic_parent_relationship","conflicting_trace_component","conflicting_business_identifiers"}
        def uncontested(edge):
            reasons=pair_reasons if edge.relation=="request_response" else parent_reasons
            return not any(u.reason in reasons and (node_events[edge.source]|node_events[edge.target]).intersection(u.event_ids) for u in relevant)
        graph=graph.model_copy(update={"edges":tuple(e for e in graph.edges if uncontested(e))})
        _,snapshot=self.intake.store.read(case_id,revision)
        sources={s["id"]:s for s in snapshot["sources"]}
        by_id={e.id:e for e in events}
        refs={r.evidence_id:r for e in events for r in e.source_evidence}
        witness_ids={eid for u in relevant for eid in u.event_ids}
        refs.update({r.evidence_id:r for e in scoped if e.id in witness_ids for r in e.source_evidence})
        findings=[];coverage=[]
        def finding(category,rule,description,affected,observed,expected=(),epistemic="unknown",detail=None):
            findings.append(ReasoningFinding(id=identity("0.3.0",rule,tuple(sorted(affected)),tuple(sorted(observed)),tuple(sorted(expected))),
                category=category,rule_id=rule,description=description,affected_event_ids=tuple(sorted(affected)),
                observation_evidence_ids=tuple(sorted(set(observed))),expectation_evidence_ids=tuple(sorted(set(expected))),
                epistemic_status=epistemic,contract_detail=detail))
        for issue in graph.unresolved_links:
            finding("data_quality",issue.reason,"Recorded identifiers do not establish a unique compatible relationship.",
                    issue.event_ids,issue.evidence_ids)
        for node in graph.nodes:
            # Identical copies retain all observation refs but do not multiply findings/calls.
            e=by_id[node.event_ids[0]]
            source=sources[e.source_evidence[0].source_id]
            candidates=[s for s in sources.values() if s["kind"]=="openapi_json" and binding(s)==binding(source)]
            choices=[c for c in snapshot["selections"] if tuple(c["binding"])==binding(source)]
            stored=next(item for item in source["events"] if item["id"]==e.id)
            projection={k:stored[k] for k in ("event_type","direction","http")}
            observation=PersistedDocument(canonical(projection),source,case_id,revision,stored["locator"])
            selected_source=sources.get(choices[0]["source_id"]) if choices else None
            contract=PersistedDocument(canonical(selected_source["data"]),selected_source,case_id,revision) if selected_source else None
            if len(candidates)>1 and (not choices or choices[0]["source_id"] is None):
                expected=[]
                for s in candidates:
                    r=reference(case_id,revision,s,"");refs[r.evidence_id]=r;expected.append(r.evidence_id)
                finding("expectation_conflict","CONTRACT_CONFLICT","Multiple applicable contracts have no explicit selection.",node.event_ids,node.evidence_ids,expected)
            if e.event_type in ("request","response"):
                result=analyze_operation(observation,contract)
                for r in result.evidence:refs[r.evidence_id]=r
                coverage.append(EventCoverage(event_id=e.id,checks=result.coverage))
                for f in result.findings:
                    finding(f.category,f.rule_id,"Captured observation violates a selected contract constraint.",node.event_ids,
                        tuple(set(f.observed.evidence_ids)|set(node.evidence_ids)),f.expected.evidence_ids,"verified_fact",f)
                if not result.findings and result.outcome=="insufficient_evidence":
                    finding("insufficient_evidence","CONTRACT_NOT_EVALUATED",result.coverage[0].reason,node.event_ids,node.evidence_ids,
                            tuple(r.evidence_id for r in result.evidence if contract and r.source_id==contract.source_id))
            else:
                coverage.append(EventCoverage(event_id=e.id,checks=(Coverage(status="not_evaluated",reason="Non-HTTP event is membership evidence only",evidence_ids=node.evidence_ids),)))
            if e.event_type=="response" and e.http and e.http.response and e.http.response.status and e.http.response.status>=400:
                finding("observed_failure","OBSERVED_HTTP_ERROR","An error HTTP status was observed; this alone does not prove a contract violation or upstream cause.",
                        node.event_ids,node.evidence_ids,epistemic="verified_fact")
        workflow=[]
        workflows=[s for s in sources.values() if s["kind"]=="workflow_json" and s["data"]["environment"]==selector.environment]
        if config.workflow_source_id:
            workflows=[s for s in workflows if s["id"]==config.workflow_source_id]
            if not workflows:raise IntakeError("INVALID_SELECTION",422)
        if len(workflows)>1:
            expected=[]
            for source in workflows:
                r=reference(case_id,revision,source,"");refs[r.evidence_id]=r;expected.append(r.evidence_id)
            finding("expectation_conflict","WORKFLOW_CONFLICT","Multiple workflows require an explicit same-revision selection.",tuple(by_id),
                tuple(r.evidence_id for e in events for r in e.source_evidence),expected)
        elif workflows:
            source=workflows[0]
            declaration=Workflow.model_validate_json(canonical(source["data"]))
            expectation=reference(case_id,revision,source,"");refs[expectation.evidence_id]=expectation
            step_refs={}
            for i,step in enumerate(declaration.steps):
                r=reference(case_id,revision,source,f"/steps/{i}");refs[r.evidence_id]=r;step_refs[step.id]=r.evidence_id
            workflow=self.evaluate_workflow(declaration,events,graph,expectation.evidence_id,step_refs)
            for step in workflow:
                if step.status in ("unknown","expected_but_not_observed","conflict"):
                    finding("insufficient_evidence","WORKFLOW_"+step.status.upper(),step.reason,step.observed_event_ids,
                            tuple(x for x in step.evidence_ids if refs[x].source_id!=source["id"]),
                            tuple(x for x in step.evidence_ids if refs[x].source_id==source["id"]))
        edges_inferred=[e for e in graph.edges if e.certainty=="inferred"]
        for edge in edges_inferred:
            finding("hypothesis","CANDIDATE_ASSOCIATION","Configured business key and operations support a candidate association, not a causal claim.",
                tuple(x for n in graph.nodes if n.id in (edge.source,edge.target) for x in n.event_ids),edge.supporting_evidence_ids,epistemic="inferred_hypothesis")
        findings=tuple(sorted(findings,key=lambda f:f.id))
        checks=[c for row in coverage for c in row.checks]
        issues=any(f.category in ("contract_violation","unexpected_response","observed_failure") for f in findings)
        outcome="issues_detected" if issues else "no_issues_in_supported_checks" if any(c.status=="pass" for c in checks) else "insufficient_evidence"
        explanation=(
            f"Observation: {len(graph.nodes)} observed event nodes from {len(events)} source records; every node links to evidence.",
            f"Relationships: {sum(e.certainty=='confirmed' for e in graph.edges)} confirmed identifier-supported links; {len(edges_inferred)} inferred candidates. Shared trace membership is not causality.",
            f"Expectation: immutable revision {revision}; {len(workflow)} declared workflow steps evaluated; contract coverage is recorded per event.",
            f"Result: {outcome}. Technical findings: " + "; ".join(f"{f.rule_id} [{f.id}]" for f in findings),
            "Limitations: missing observations cannot establish non-execution; ambiguous identifiers/expectations remain unresolved.",
            "Next evidence: inspect cited observations and selected contract/workflow, then obtain missing identifiers or capture a bounded integration test.",
            "Fix verification: not_tested. These imported observations did not execute a correction.",
        )
        explanation += tuple(
            f"Finding {f.id}: {f.description} " +
            (f"Instance {f.contract_detail.instance_pointer or '/'}; selected schema {f.contract_detail.schema_pointer}. " if f.contract_detail else "") +
            f"Observation evidence: {', '.join(f.observation_evidence_ids) or 'not established'}. " +
            f"Expectation evidence: {', '.join(f.expectation_evidence_ids) or 'not established'}. " +
            f"Epistemic status: {f.epistemic_status}; fix verification: not_tested."
            for f in findings)
        return AnalysisResult(analysis_id=identity("0.3.0",case_id,revision,selector.model_dump(mode="json"),config.model_dump(mode="json"),tuple(sorted(by_id))),
            investigation_id=case_id,revision=revision,selector=selector,config=config,outcome=outcome,event_ids=tuple(sorted(by_id)),findings=findings,
            coverage=tuple(sorted(coverage,key=lambda c:c.event_id)),graph=graph,workflow=tuple(workflow),
            evidence=tuple(refs[k] for k in sorted(refs)),mermaid=mermaid(graph),technical_explanation=explanation)

    @staticmethod
    def evaluate_workflow(workflow,events,graph,expected,step_refs):
        by_id={e.id:e for e in events};nodes={n.id:n for n in graph.nodes}
        matches={s.id:[] for s in workflow.steps}
        ambiguous=set()
        for n in graph.nodes:
            e=by_id[n.event_ids[0]]
            if e.event_type!="request" or not e.http or not e.http.path:continue
            selected=[s for s in workflow.steps if s.service==e.service and s.method==e.http.method and route_matches(e.http.path,s.path)]
            if len(selected)>1:ambiguous.update(s.id for s in selected)
            for step in selected:matches[step.id].append(n)
        paired={edge.source:by_id[nodes[edge.target].event_ids[0]] for edge in graph.edges if edge.relation=="request_response"}
        state={};pending=set(matches)
        while pending:
            ready=sorted(s for s in pending if all(d.source in state for d in workflow.dependencies if d.to==s))
            for sid in ready:
                incoming=[d for d in workflow.dependencies if d.to==sid]
                conditions=[];support={expected,step_refs[sid]};observed=[]
                for n in matches[sid]:support.update(n.evidence_ids);observed.extend(n.event_ids)
                for d in incoming:
                    prev=state[d.source];support.update(prev.evidence_ids)
                    if prev.status=="not_applicable":conditions.append(False);continue
                    if not matches[d.source] or prev.status in ("unknown","conflict"):
                        conditions.append(None);continue
                    if d.when=="always":conditions.append(True);continue
                    statuses=[]
                    for n in matches[d.source]:
                        response=paired.get(n.id)
                        status=response.http.response.status if response and response.http and response.http.response else None
                        if response:support.update(r.evidence_id for r in response.source_evidence)
                        statuses.append(None if status is None else 200<=status<300)
                    conditions.append(True if statuses and all(x is True for x in statuses) else False if statuses and all(x is False for x in statuses) else None)
                if any(u.reason == "ambiguous_reused_trace" for u in graph.unresolved_links):
                    status,reason="unknown","Reused trace membership is ambiguous; narrow the transaction selection before evaluating expectations."
                elif sid in ambiguous:
                    status,reason="conflict","One observation matches multiple declared workflow steps."
                elif False in conditions:
                    status,reason=("conflict","A step was observed although its declared prerequisite was false.") if observed else ("not_applicable","A declared prerequisite was false; no missing-step conclusion applies.")
                elif None in conditions:
                    status,reason="unknown","Prerequisite response or membership evidence is insufficient; no missing-step conclusion applies."
                elif observed:
                    status,reason="observed","The declared operation was observed; business success is not implied."
                else:
                    status,reason="expected_but_not_observed","Declared operation expected but not observed in this selection; this does not prove non-execution or failure."
                state[sid]=WorkflowState(step_id=sid,status=status,reason=reason,observed_event_ids=tuple(sorted(observed)),evidence_ids=tuple(sorted(support)))
                pending.remove(sid)
        return [state[s.id] for s in workflow.steps]
