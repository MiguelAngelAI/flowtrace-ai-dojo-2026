"""Computed T03 ground truth. Synthetic observations, not executed service runs."""
from copy import deepcopy
import json
from pathlib import Path
import random
import pytest
from jsonschema import validate
from flowtrace.adapters.evidence import canonical
from flowtrace.adapters.sqlite import Store
from flowtrace.application.intake import IntakeService
from flowtrace.application.transactions import TransactionService
from flowtrace.domain.intake import CreateCase, ImportManifest, IntakeError
from flowtrace.domain.transactions import CorrelationConfig, CandidateRule, TransactionSelector, AnalysisResult
from flowtrace.domain.correlation import reconstruct, mermaid


def observation(service, request, *, response=False, parent=None, trace="trace-a", attempt=1, status=201, body=None, timestamp="2026-11-20T15:00:00Z"):
    direction="response" if response else "request"
    return dict(service=service,record=dict(event_type=direction,direction=direction,trace_id=trace,request_id=request,
        span_id=request,parent_span_id=parent,attempt=attempt,timestamp=timestamp,
        http=dict(method="POST",path="/"+service,**{direction:dict(**({"status":status} if response else {}),
        body=dict(state="present",media_type="application/json",value=body if body is not None else ({"status":"ok"} if response else {"order_id":"order-a","amount":1,"currency":"CRC"}))) })))


def contract(service):
    schema=dict(type="object",properties={"order_id":{"type":"string"},"amount":{"type":"integer","minimum":1},"currency":{"type":"string","enum":["CRC","USD"]}},required=["order_id","amount","currency"])
    return dict(openapi="3.0.3",info={"title":"Synthetic "+service,"version":"1"},paths={"/"+service:{"post":{
        "requestBody":{"required":True,"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Input"}}}},
        "responses":{str(code):{"description":"Synthetic response","content":{"application/json":{"schema":{"type":"object"}}}} for code in (201,422,502)}}}},components={"schemas":{"Input":schema}})


def workflow(services=("orders","payments","inventory")):
    return dict(schema_version="1.0",workflow_id="checkout",environment="demo",steps=[dict(id=str(i),service=s,method="POST",path="/"+s) for i,s in enumerate(services)],
        dependencies=[{"from":"0","to":"1","when":"always"},{"from":"1","to":"2","when":"source_response_2xx"}])


def scenario(valid=False):
    data=[observation("orders","o"),observation("payments","p",parent="o",body={"order_id":"order-a","amount":1,**({"currency":"CRC"} if valid else {})}),
          observation("payments","p",parent="o",response=True,status=201 if valid else 422),observation("orders","o",response=True,status=201 if valid else 502)]
    if valid:data += [observation("inventory","i",parent="o"),observation("inventory","i",parent="o",response=True)]
    return data


@pytest.fixture
def setup(tmp_path):
    intake=IntakeService(Store(tmp_path/"transactions.sqlite3"))
    case=intake.store.create(CreateCase(name="synthetic T03"))["id"]
    return intake,TransactionService(intake),case


def load(setup,records,contracts=None,flow=True,environment="demo"):
    intake,service,case=setup
    files=[];uploads={}
    for i,item in enumerate(records):
        key="event"+str(i)
        files.append(dict(upload_id=key,kind="events_json",service=item["service"],environment=environment,api_version="1"))
        uploads[key]=(key+".json",canonical([item["record"]]))
    if contracts is None:contracts=[contract(s) for s in sorted({r["service"] for r in records})]
    for i,doc in enumerate(contracts):
        key="contract"+str(i);svc=next(iter(doc["paths"])).split("/")[1]
        files.append(dict(upload_id=key,kind="openapi_json",service=svc,environment=environment,api_version="1"))
        uploads[key]=(key+".json",canonical(doc))
    if flow:
        files.append(dict(upload_id="workflow",kind="workflow_json"));uploads["workflow"]=("workflow.json",canonical(workflow()))
    revision=intake.get_case(case)["revision"]
    result=intake.import_files(case,ImportManifest.model_validate_json(canonical(dict(base_revision=revision,files=files))),uploads)
    return result["revision"]


def selector(value="trace-a",ns="trace_id",environment="demo",**kwargs):
    return TransactionSelector(environment=environment,identifier_namespace=ns,identifier_value=value,**kwargs)


def edge_semantics(result,events,confirmed=True):
    by_id={e.id:e for e in events};nodes={n.id:n for n in result.graph.nodes}
    return {(by_id[nodes[e.source].event_ids[0]].request_id,by_id[nodes[e.target].event_ids[0]].request_id,e.relation)
            for e in result.graph.edges if (e.certainty=="confirmed") == confirmed}


def assert_provenance(setup,result):
    intake,service,case=setup
    validate(result.model_dump(mode="json"),AnalysisResult.model_json_schema())
    refs={r.evidence_id:r for r in result.evidence}
    for start in range(0,len(refs),50):
        assert intake.evidence(case,result.revision,list(refs)[start:start+50])
    for n in result.graph.nodes:
        assert n.event_ids and set(n.evidence_ids)<=refs.keys()
    nodes={n.id for n in result.graph.nodes}
    for e in result.graph.edges:
        assert {e.source,e.target}<=nodes and set(e.supporting_evidence_ids)<=refs.keys()
    for f in result.findings:
        assert set(f.observation_evidence_ids+f.expectation_evidence_ids)<=refs.keys()
        if f.contract_detail:assert f.observation_evidence_ids and f.expectation_evidence_ids
        assert f.verification.status=="not_tested"


@pytest.mark.parametrize("valid",[False,True],ids=["D01","D02"])
def test_ground_truth_checkout(setup,valid):
    intake,service,case=setup;rev=load(setup,scenario(valid))
    result=service.analyze(case,rev,selector());events=service.events(case,rev)
    expected={("o","o","request_response"),("p","p","request_response"),("o","p","parent_call")}
    if valid:expected|={("i","i","request_response"),("o","i","parent_call")}
    actual=edge_semantics(result,events)
    assert actual==expected
    assert len(result.graph.nodes)==(6 if valid else 4)
    violations=[f for f in result.findings if f.contract_detail]
    assert len(violations)==(0 if valid else 1)
    if not valid:
        assert violations[0].rule_id=="REQ_REQUIRED_FIELD" and violations[0].contract_detail.instance_pointer=="/currency"
        assert result.workflow[2].status=="not_applicable"
        assert all(f.rule_id!="WORKFLOW_EXPECTED_BUT_NOT_OBSERVED" for f in result.findings)
    else:assert all(s.status=="observed" for s in result.workflow)
    assert_provenance(setup,result)
    # Actual computed fixture counts; do not infer production accuracy.
    metrics=dict(scenario="D02" if valid else "D01",true_positive=len(actual&expected),false_positive=len(actual-expected),false_negative=len(expected-actual))
    metrics.update(precision=metrics["true_positive"]/len(actual),recall=metrics["true_positive"]/len(expected))
    out=Path("artifacts/t03");out.mkdir(parents=True,exist_ok=True)
    (out/(metrics["scenario"]+"-metrics.json")).write_text(json.dumps(metrics),encoding="utf-8")


@pytest.mark.parametrize("amount,rule",[("1","BODY_TYPE"),(0,"BODY_MINIMUM")])
def test_d03_type_and_constraint(setup,amount,rule):
    rows=[observation("payments","p",body={"order_id":"order-a","amount":amount,"currency":"CRC"})]
    rev=load(setup,rows,flow=False);result=setup[1].analyze(setup[2],rev,selector())
    assert [f.rule_id for f in result.findings if f.contract_detail]==[rule]
    assert_provenance(setup,result)


@pytest.mark.parametrize("status,violation",[(500,True),(422,False)])
def test_d04_error_is_not_automatically_contract_violation(setup,status,violation):
    rev=load(setup,[observation("payments","p"),observation("payments","p",response=True,status=status)],flow=False)
    result=setup[1].analyze(setup[2],rev,selector())
    assert any(f.rule_id=="UNEXPECTED_RESPONSE" for f in result.findings)==violation
    assert any(f.category=="observed_failure" for f in result.findings)


@pytest.mark.parametrize("mode",["not_captured","empty","null","no_contract","no_ids"])
def test_d05_unknown_vs_missing(setup,mode):
    row=observation("payments","p")
    if mode=="not_captured":row["record"]["http"]["request"]["body"]={"state":"not_captured"}
    if mode in ("empty","null"):row["record"]["http"]["request"]["body"]["value"]={} if mode=="empty" else None
    if mode=="no_ids":
        row["record"].update(trace_id=None,request_id=None,span_id=None,http=None)
    rev=load(setup,[row],contracts=[] if mode=="no_contract" else None,flow=False)
    ev=setup[1].events(setup[2],rev)[0]
    result=setup[1].analyze(setup[2],rev,selector(ev.id,"event_id") if mode=="no_ids" else selector())
    assert result.outcome==("issues_detected" if mode in ("empty","null") else "insufficient_evidence")
    assert not result.graph.edges
    assert any(u.reason=="unpaired_request" for u in result.graph.unresolved_links)


def candidate_config():
    return CorrelationConfig(business_namespace="order",business_pointer="/http/request/body/value/order_id",
        candidate_rules=(CandidateRule(source_service="orders",source_method="POST",source_path="/orders",target_service="payments",target_method="POST",target_path="/payments"),))


@pytest.mark.parametrize("parents",[0,1,2])
def test_d06_candidates_are_never_causality(setup,parents):
    rows=[observation("orders",str(i),trace=None) for i in range(parents)]+[observation("payments","p",trace=None)]
    rev=load(setup,rows,flow=False);config=candidate_config()
    result=setup[1].analyze(setup[2],rev,selector("order-a","business:order"),config)
    assert not any(e.certainty=="confirmed" for e in result.graph.edges)
    assert len(result.graph.edges)==int(parents==1)
    if parents==2:assert any(u.reason=="multiple_business_candidates" for u in result.graph.unresolved_links)
    assert_provenance(setup,result)


def test_timestamp_proximity_without_business_configuration_has_no_edges(setup):
    rev=load(setup,[observation("orders","o"),observation("payments","p")],flow=False)
    assert not setup[1].analyze(setup[2],rev,selector()).graph.edges


def test_d08_retries_skew_and_duplicates(setup):
    rows=[observation("payments","p1",attempt=1),observation("payments","p1",attempt=1,response=True,status=422,timestamp="2026-11-20T14:59:00Z"),
          observation("payments","p2",attempt=2),observation("payments","p2",attempt=2,response=True)]
    rows.append(deepcopy(rows[0]))
    rev=load(setup,rows,flow=False);result=setup[1].analyze(setup[2],rev,selector())
    assert edge_semantics(result,setup[1].events(setup[2],rev))=={("p1","p1","request_response"),("p2","p2","request_response")}
    assert len(result.graph.nodes)==4 and len(result.event_ids)==5
    assert any(len(n.event_ids)==2 and len(n.evidence_ids)==2 for n in result.graph.nodes)
    assert_provenance(setup,result)


@pytest.mark.parametrize("field,value",[("trace_id","wrong"),("span_id","wrong"),("request_id","wrong"),("attempt",2)])
def test_conflicting_pair_identifiers_never_pair(setup,field,value):
    a=observation("payments","p");b=observation("payments","p",response=True);b["record"][field]=value
    rev=load(setup,[a,b],flow=False)
    result=setup[1].analyze(setup[2],rev,selector())
    assert not result.graph.edges
    if field=="trace_id":
        assert any(u.reason=="conflicting_pair_identifiers" for u in result.graph.unresolved_links)
        assert len(result.graph.nodes)==1 and len(result.evidence)>=2
        assert_provenance(setup,result)


def test_d09_environment_partition_and_reused_root_conflict(setup):
    rows=[observation("orders","o1"),observation("orders","o2",body={"order_id":"other","amount":1,"currency":"CRC"})]
    load(setup,rows,flow=False)
    rev=load(setup,[observation("payments","p",parent="o1")],flow=False,environment="different")
    result=setup[1].analyze(setup[2],rev,selector(),candidate_config())
    assert len(result.graph.nodes)==2 and not result.graph.edges
    assert any(u.reason=="ambiguous_reused_trace" for u in result.graph.unresolved_links)
    assert all(e.environment=="demo" for e in setup[1].events(setup[2],rev) if e.id in result.event_ids)
    catalog=setup[1].catalog(setup[2],rev,candidate_config())
    assert {e.selector.environment for e in catalog.entries}=={"demo","different"}


def test_cycle_and_ambiguous_parent_suppressed(setup):
    rev=load(setup,[observation("orders","o",parent="p"),observation("payments","p",parent="o")],flow=False)
    result=setup[1].analyze(setup[2],rev,selector())
    assert not result.graph.edges and any(u.reason=="cyclic_parent_relationship" for u in result.graph.unresolved_links)


def test_disagreeing_parent_identifiers_preserved(setup):
    rows=[observation("orders","o1"),observation("orders","o2"),observation("payments","p",parent="o1")]
    rows[-1]["record"]["parent_request_id"]="o2"
    rev=load(setup,rows,flow=False)
    result=setup[1].analyze(setup[2],rev,selector(),CorrelationConfig(propagated_parent_requests=True))
    assert not result.graph.edges
    assert any(u.reason=="ambiguous_or_missing_parent" for u in result.graph.unresolved_links)


def test_request_parent_recovers_missing_trace_membership(setup):
    rows=[observation("orders","o",trace=None),observation("payments","p",trace=None)]
    rows[-1]["record"]["parent_request_id"]="o"
    rev=load(setup,rows,flow=False)
    result=setup[1].analyze(setup[2],rev,selector("o","request_id:orders"),CorrelationConfig(propagated_parent_requests=True))
    assert len(result.graph.nodes)==2 and len(result.graph.edges)==1
    assert result.graph.edges[0].relation=="parent_call"


@pytest.mark.parametrize("response_status,expected",[(422,"not_applicable"),(201,"expected_but_not_observed"),(None,"unknown")])
def test_conditional_workflow_does_not_invent_inventory_failure(setup,response_status,expected):
    rows=[observation("orders","o"),observation("payments","p",parent="o")]
    if response_status is not None:rows.append(observation("payments","p",parent="o",response=True,status=response_status))
    rev=load(setup,rows);result=setup[1].analyze(setup[2],rev,selector())
    assert result.workflow[2].status==expected
    assert len(result.graph.nodes)==len(rows)
    assert all(f.epistemic_status=="unknown" for f in result.findings if f.rule_id.startswith("WORKFLOW_"))
    assert_provenance(setup,result)


def test_ambiguous_routes_and_unsupported_schemas(setup):
    doc=contract("payments");op=doc["paths"].pop("/payments")
    doc["paths"]={"/payments/{a}":deepcopy(op),"/payments/{b}":deepcopy(op)}
    for name,entry in doc["paths"].items():entry["parameters"]=[{"name":"a" if "{a}" in name else "b","in":"path","required":True,"schema":{"type":"string"}}]
    row=observation("payments","p");row["record"]["http"]["path"]="/payments/1"
    rev=load(setup,[row],[doc],flow=False);result=setup[1].analyze(setup[2],rev,selector())
    assert result.outcome=="insufficient_evidence"
    assert any("unique" in c.reason for row in result.coverage for c in row.checks)


def test_contract_conflict_no_arbitrary_latest_selection(setup):
    a=contract("payments");b=deepcopy(a);b["components"]["schemas"]["Input"]["required"].append("other")
    rev=load(setup,[observation("payments","p")],[a,b],flow=False)
    result=setup[1].analyze(setup[2],rev,selector())
    assert any(f.rule_id=="CONTRACT_CONFLICT" and len(f.expectation_evidence_ids)==2 for f in result.findings)
    assert not any(f.contract_detail for f in result.findings)
    assert_provenance(setup,result)


@pytest.mark.parametrize("keyword,value",[("pattern","^a"),("oneOf",[{"type":"object"}])])
def test_unsupported_schemas_cannot_pass(setup,keyword,value):
    doc=contract("payments");doc["components"]["schemas"]["Input"][keyword]=value
    rev=load(setup,[observation("payments","p")],[doc],flow=False)
    result=setup[1].analyze(setup[2],rev,selector())
    assert result.outcome=="insufficient_evidence"
    assert any(c.status=="unsupported" for row in result.coverage for c in row.checks)


def test_determinism_after_shuffling_engine_input(setup):
    rev=load(setup,scenario(True));events=setup[1].events(setup[2],rev)
    expected=reconstruct(events)
    for seed in range(12):
        shuffled=events[:];random.Random(seed).shuffle(shuffled)
        assert reconstruct(shuffled)==expected
    assert setup[1].analyze(setup[2],rev,selector())==setup[1].analyze(setup[2],rev,selector())


def test_renamed_ids_and_services_compute_equivalent_edges(setup):
    rows=scenario(True)
    for row in rows:
        row["service"]="renamed_"+row["service"]
        r=row["record"];r["http"]["path"]="/"+row["service"]
        for key in ("trace_id","span_id","request_id","parent_span_id"):
            if r.get(key):r[key]="z_"+r[key]
    rev=load(setup,rows,flow=False)
    result=setup[1].analyze(setup[2],rev,selector("z_trace-a"))
    assert edge_semantics(result,setup[1].events(setup[2],rev))=={("z_o","z_o","request_response"),("z_p","z_p","request_response"),("z_i","z_i","request_response"),("z_o","z_p","parent_call"),("z_o","z_i","parent_call")}
    assert not any(f.contract_detail for f in result.findings)


def test_mermaid_untrusted_label_and_graph_equivalence(setup):
    row=observation('hostile"<script>\nclick x "url" %%','p')
    rev=load(setup,[row],contracts=[],flow=False)
    result=setup[1].analyze(setup[2],rev,selector())
    assert '<script>' not in result.mermaid and '"url"' not in result.mermaid and '%%' not in result.mermaid
    assert len(result.mermaid.splitlines())==1+len(result.graph.nodes)+len(result.graph.edges)
    for n in result.graph.nodes:assert n.id in result.mermaid


def test_examples_excluded_and_old_revision_retained(setup):
    rev=load(setup,scenario(False));before=setup[1].analyze(setup[2],rev,selector())
    example=observation("inventory","i");example["record"]["event_type"]="example"
    later=load(setup,[example],contracts=[],flow=False)
    assert setup[1].analyze(setup[2],rev,selector())==before
    catalog=setup[1].catalog(setup[2],later)
    assert len(catalog.excluded_example_ids)==1
    assert len(setup[1].analyze(setup[2],later,selector()).graph.nodes)==4


def test_selector_interval_and_invalid_scope(setup):
    rev=load(setup,scenario(False));service=setup[1];case=setup[2]
    with pytest.raises(IntakeError):service.analyze(case,rev,selector(environment="absent"))
    with pytest.raises(IntakeError):service.analyze(case,rev,selector(start="2026-11-20T16:00:00Z"))
    with pytest.raises(ValueError):selector(start="2026-11-20T16:00:00")
    assert service.analyze(case,rev,selector(start="2026-11-20T14:00:00Z",end="2026-11-20T16:00:00Z"))


def test_missing_trace_cannot_bridge_conflicting_known_traces(setup):
    rows=[observation("orders","a",trace="first"),observation("payments","b",trace=None),observation("inventory","c",trace="second")]
    rows[1]["record"]["parent_request_id"]="a";rows[2]["record"]["parent_request_id"]="b"
    rev=load(setup,rows,flow=False);config=CorrelationConfig(propagated_parent_requests=True)
    graph=reconstruct(setup[1].events(setup[2],rev),config)
    assert not graph.edges and any(u.reason=="conflicting_trace_component" for u in graph.unresolved_links)
    result=setup[1].analyze(setup[2],rev,selector("first"),config)
    assert len(result.graph.nodes)==1


def test_impossible_reused_span_suppresses_parent_claim(setup):
    rows=[observation("orders","a"),observation("payments","b",parent="a")]
    rows[1]["record"]["span_id"]="a"
    rev=load(setup,rows,flow=False);result=setup[1].analyze(setup[2],rev,selector())
    assert not result.graph.edges
    assert any(u.reason=="reused_span_identity" for u in result.graph.unresolved_links)


@pytest.mark.parametrize("change",["missing_time","outside_window","different_key","redacted","conflicting_trace"])
def test_candidate_negative_controls(setup,change):
    rows=[observation("orders","a"),observation("payments","b")]
    b=rows[1]["record"]
    if change=="missing_time":b["timestamp"]=None
    if change=="outside_window":b["timestamp"]="2026-11-20T15:00:03Z"
    if change=="different_key":b["http"]["request"]["body"]["value"]["order_id"]="other"
    if change=="redacted":b["http"]["request"]["body"]={"state":"redacted"}
    if change=="conflicting_trace":b["trace_id"]="other"
    rev=load(setup,rows,flow=False)
    graph=reconstruct(setup[1].events(setup[2],rev),candidate_config())
    assert not graph.edges


def test_duplicate_identifier_responses_are_ambiguous_not_arbitrarily_paired(setup):
    rows=[observation("payments","p"),observation("payments","p",response=True,status=201),observation("payments","p",response=True,status=422)]
    rev=load(setup,rows,flow=False);result=setup[1].analyze(setup[2],rev,selector())
    assert not result.graph.edges
    assert any(u.reason=="ambiguous_request_response" for u in result.graph.unresolved_links)


def test_missing_timestamps_do_not_block_explicit_edges(setup):
    rows=scenario(False)
    for row in rows:row["record"]["timestamp"]=None
    rev=load(setup,rows);result=setup[1].analyze(setup[2],rev,selector())
    assert len(result.graph.edges)==3 and all(n.lane=="unordered" for n in result.graph.nodes)


def test_retry_mixed_responses_keep_workflow_unknown(setup):
    rows=[observation("orders","o"),observation("payments","p1",parent="o",attempt=1),observation("payments","p1",parent="o",attempt=1,response=True,status=422),
        observation("payments","p2",parent="o",attempt=2),observation("payments","p2",parent="o",attempt=2,response=True,status=201)]
    rev=load(setup,rows);result=setup[1].analyze(setup[2],rev,selector())
    assert result.workflow[2].status=="unknown"
    assert not any(f.rule_id=="WORKFLOW_EXPECTED_BUT_NOT_OBSERVED" for f in result.findings)


def test_observed_step_with_false_prerequisite_is_conflict_not_missing(setup):
    rows=scenario(False)+[observation("inventory","i",parent="o")]
    rev=load(setup,rows);result=setup[1].analyze(setup[2],rev,selector())
    assert result.workflow[2].status=="conflict"
    assert result.workflow[2].observed_event_ids


def test_multiple_workflows_require_explicit_selection(setup):
    rev=load(setup,scenario(False));intake,service,case=setup
    doc=workflow();doc["workflow_id"]="other"
    m=ImportManifest.model_validate_json(canonical(dict(base_revision=rev,files=[dict(upload_id="w",kind="workflow_json")])))
    result=intake.import_files(case,m,{"w":("other.json",canonical(doc))})
    analysis=service.analyze(case,result["revision"],selector())
    assert not analysis.workflow and any(f.rule_id=="WORKFLOW_CONFLICT" for f in analysis.findings)
    source=result["sources"][0]["id"]
    chosen=service.analyze(case,result["revision"],selector(),CorrelationConfig(workflow_source_id=source))
    assert chosen.workflow[2].status=="not_applicable"
    assert_provenance(setup,analysis)


def test_explicit_contract_choice_changes_new_revision_only(setup):
    a=contract("payments");b=deepcopy(a);b["components"]["schemas"]["Input"]["required"].append("extra")
    rev=load(setup,[observation("payments","p")],[a,b],flow=False);intake,service,case=setup
    before=service.analyze(case,rev,selector())
    sources=intake.get_case(case,rev)["sources"]
    sid=next(s["id"] for s in sources if s["display_name"]=="contract1.json")
    m=ImportManifest.model_validate_json(canonical(dict(base_revision=rev,contract_selections=[dict(service="payments",environment="demo",api_version="1",source_id=sid)])))
    next_rev=intake.import_files(case,m,{})["revision"]
    after=service.analyze(case,next_rev,selector())
    assert any(f.contract_detail and f.contract_detail.instance_pointer=="/extra" for f in after.findings)
    assert service.analyze(case,rev,selector())==before
    assert_provenance(setup,after)


def test_source_case_revision_cannot_leak_into_analysis(setup):
    rev=load(setup,scenario(False));intake,service,case=setup
    other=intake.store.create(CreateCase(name="other"))["id"]
    with pytest.raises(IntakeError):service.analyze(other,rev,selector())
    with pytest.raises(IntakeError):service.analyze(case,rev+1,selector())


def test_unbound_environments_do_not_join_across_sources(setup):
    rev=load(setup,[observation("orders","o"),observation("payments","p",parent="o")],contracts=[],flow=False,environment=None)
    events=setup[1].events(setup[2],rev)
    result=setup[1].analyze(setup[2],rev,selector(events[0].id,"event_id",None))
    assert len(result.event_ids)==1 and not result.graph.edges
    with pytest.raises(IntakeError):setup[1].analyze(setup[2],rev,selector(environment=None))


def test_graph_bound_is_explicit_not_truncation(setup):
    intake,service,case=setup
    rows=[observation("payments",str(i))["record"] for i in range(201)]
    m=ImportManifest.model_validate_json(canonical(dict(base_revision=0,files=[dict(upload_id="f",kind="events_json",service="payments",environment="demo",api_version="1")])))
    rev=intake.import_files(case,m,{"f":("many.json",canonical(rows))})["revision"]
    with pytest.raises(IntakeError) as exc:service.analyze(case,rev,selector())
    assert exc.value.code=="LIMIT_EXCEEDED"


def test_engine_never_uses_test_oracles_or_fixture_names():
    for name in ("domain/correlation.py","application/transactions.py"):
        source=Path("backend/flowtrace",name).read_text()
        assert "oracle.json" not in source and "fixtures/" not in source
        assert all(literal not in source for literal in ('"payments"','"inventory"','"orders"'))


def test_missing_steps_have_distinct_expectation_provenance(setup):
    rev=load(setup,[observation("unrelated","r")],flow=False)
    doc=workflow();doc["dependencies"]=[]
    intake,service,case=setup
    m=ImportManifest.model_validate_json(canonical(dict(base_revision=rev,files=[dict(upload_id="w",kind="workflow_json")])))
    rev=intake.import_files(case,m,{"w":("independent.json",canonical(doc))})["revision"]
    result=service.analyze(case,rev,selector())
    missing=[f for f in result.findings if f.rule_id=="WORKFLOW_EXPECTED_BUT_NOT_OBSERVED"]
    assert len(missing)==3 and len({f.id for f in missing})==3
    assert len({f.expectation_evidence_ids for f in missing})==3
    assert all(not f.observation_evidence_ids for f in missing)
    assert_provenance(setup,result)


@pytest.mark.parametrize("basis",["request","span","neither","wrong_service"])
def test_pairing_supported_identity_bases(setup,basis):
    rows=[observation("payments","p"),observation("payments","p",response=True)]
    for row in rows:
        if basis in ("request","neither"):row["record"]["span_id"]=None
        if basis in ("span","neither"):row["record"]["request_id"]=None
    if basis=="wrong_service":rows[1]["service"]="orders"
    rev=load(setup,rows,flow=False);result=setup[1].analyze(setup[2],rev,selector())
    assert len(result.graph.edges)==int(basis in ("request","span"))
    assert_provenance(setup,result)


def test_contract_preparation_is_reused_only_within_one_analysis(setup, monkeypatch):
    from flowtrace.adapters import openapi
    intake, service, case = setup
    revision = load(setup, scenario(True))
    original = openapi.prepare_contract
    calls = []
    def counted(source):
        calls.append((source.investigation_id, source.revision, source.source_id))
        return original(source)
    monkeypatch.setattr(openapi, "prepare_contract", counted)
    first = service.analyze(case, revision, selector())
    assert len(calls) == 3  # Three contracts, six actual events.
    assert len(set(calls)) == 3
    second = service.analyze(case, revision, selector())
    assert len(calls) == 6  # No process-wide preparation or result cache.
    assert first == second
    assert_provenance(setup, second)
