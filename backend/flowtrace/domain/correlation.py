"""Deterministic, transport-independent membership and conservative graph rules."""
from collections import defaultdict
from datetime import datetime
import hashlib
import json
import re
from flowtrace.domain.intake import StoredEvent
from flowtrace.domain.transactions import (
    CorrelationConfig, GraphNode, GraphEdge, InvestigationGraph, UnresolvedLink,
    TransactionSelector, TransactionEntry, TransactionCatalog,
)


def identity(*parts):
    return hashlib.sha256(json.dumps(parts, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()[:32]


def partition(event):
    return event.environment if event.environment is not None else "unbound:" + event.source_evidence[0].source_id


def instant(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00")) if value else None


def business_value(event, config):
    path = config.business_pointer
    if not path or not path.startswith("/http/request/body/value/"):
        return None
    body = event.http.request.body if event.http and event.http.request else None
    if body is None or body.state != "present" or body.redacted_paths:
        return None
    value = body.value
    try:
        for key in path[len("/http/request/body/value/"):].split("/"):
            if re.search(r"~(?![01])", key):
                return None
            key = key.replace("~1", "/").replace("~0", "~")
            value = value[key] if isinstance(value, dict) else value[int(key)]
    except (KeyError, IndexError, TypeError, ValueError):
        return None
    return value if isinstance(value, str) and value.strip() and set(value.strip()) != {"0"} else None


def observations(events):
    """Coalesce only exact duplicate identified observations, retaining every source."""
    groups = defaultdict(list)
    for event in events:
        if event.event_type == "example":
            continue
        fields = event.model_dump(mode="json", exclude={"id", "source_evidence", "investigation_id", "revision"})
        key = identity(partition(event), fields) if event.request_id or event.span_id else event.id
        groups[key].append(event)
    return [tuple(sorted(group, key=lambda e:e.id)) for _, group in sorted(groups.items())]


def evidence_ids(group):
    return tuple(sorted({ref.evidence_id for event in group for ref in event.source_evidence}))


def ids(group):
    return tuple(sorted(e.id for e in group))


def compatible(a, b):
    if partition(a) != partition(b):
        return False
    if a.trace_id and b.trace_id and a.trace_id != b.trace_id:
        return False
    return True


def same_operation(a, b):
    if not a.http or not b.http:
        return False
    return all(not x or not y or x == y for x,y in ((a.http.method,b.http.method),(a.http.path,b.http.path)))


def reconstruct(events, config=CorrelationConfig()):
    groups = observations(events)
    nodes, edges, unresolved = [], [], []
    node_ids = {ids(g): "n" + identity(ids(g)) for g in groups}
    for group in groups:
        e = group[0]
        label = " ".join(str(x) for x in (e.service or "unbound", e.event_type,
            e.http.method if e.http else None, e.http.path if e.http else None) if x)
        nodes.append(GraphNode(id=node_ids[ids(group)], event_ids=ids(group), label=label,
            service=e.service, timestamp=e.timestamp, lane="timed" if e.timestamp else "unordered", evidence_ids=evidence_ids(group)))
    def issue(reason, involved):
        involved = tuple(involved)
        unresolved.append(UnresolvedLink(reason=reason, event_ids=tuple(sorted({e.id for g in involved for e in g})),
            evidence_ids=tuple(sorted({x for g in involved for x in evidence_ids(g)}))))
    def edge(a,b,relation,reason,certainty="confirmed"):
        source,target=node_ids[ids(a)],node_ids[ids(b)]
        edges.append(GraphEdge(id="e"+identity(source,target,relation), source=source,target=target,
            relation=relation, certainty=certainty, reason_code=reason,
            supporting_evidence_ids=tuple(sorted(set(evidence_ids(a)+evidence_ids(b)))),
            assumptions=("Configured operations/business key and bounded timestamp proximity; not causality.",) if certainty=="inferred" else ()))
    requests=[g for g in groups if g[0].event_type=="request"]
    responses=[g for g in groups if g[0].event_type=="response"]
    span_groups=defaultdict(list)
    for g in requests:
        a=g[0]
        if a.trace_id and a.span_id:span_groups[(partition(a),a.trace_id,a.span_id)].append(g)
    reused={ids(g) for gs in span_groups.values() if len(gs)>1 for g in gs}
    for gs in span_groups.values():
        if len(gs)>1:issue("reused_span_identity",gs)
    response_requests=defaultdict(list)
    response_spans=defaultdict(list)
    request_ids=defaultdict(list)
    for g in requests:
        if g[0].request_id:request_ids[g[0].request_id].append(g)
    for g in responses:
        b=g[0]
        if b.request_id:response_requests[(partition(b),b.service,b.request_id)].append(g)
        if b.trace_id and b.span_id:response_spans[(partition(b),b.service,b.trace_id,b.span_id)].append(g)
    pairs=[]
    for req in requests:
        a=req[0]
        if ids(req) in reused:continue
        candidates={ids(g):g for g in response_requests.get((partition(a),a.service,a.request_id),[]) + response_spans.get((partition(a),a.service,a.trace_id,a.span_id),[])}
        for _,resp in sorted(candidates.items()):
            b=resp[0]
            if partition(a)!=partition(b) or not a.service or a.service!=b.service:
                continue
            basis=(a.request_id and a.request_id==b.request_id) or (a.trace_id and a.trace_id==b.trace_id and a.span_id and a.span_id==b.span_id)
            if not basis:
                continue
            conflict=not compatible(a,b) or any(x and y and x!=y for x,y in ((a.span_id,b.span_id),(a.request_id,b.request_id),(a.parent_span_id,b.parent_span_id),(a.parent_request_id,b.parent_request_id)))
            if conflict:
                issue("conflicting_pair_identifiers",(req,resp));continue
            if a.attempt!=b.attempt or not same_operation(a,b):
                continue
            pairs.append((req,resp))
    request_counts=defaultdict(int);response_counts=defaultdict(int)
    for req,resp in pairs:
        request_counts[ids(req)]+=1;response_counts[ids(resp)]+=1
    for req,resp in pairs:
        if request_counts[ids(req)]==1 and response_counts[ids(resp)]==1:
            edge(req,resp,"request_response","unique_scoped_identifier_pair")
        else:
            issue("ambiguous_request_response",(req,resp))
    paired={edge.target for edge in edges}
    paired_requests={edge.source for edge in edges}
    for req in requests:
        if node_ids[ids(req)] not in paired_requests:
            issue("unpaired_request",(req,))
    for resp in responses:
        if node_ids[ids(resp)] not in paired:
            issue("unpaired_response",(resp,))
    for child in requests:
        c=child[0]; options=[]
        if ids(child) in reused:continue
        if c.parent_span_id:
            options.append([g for g in span_groups.get((partition(c),c.trace_id,c.parent_span_id),[]) if g!=child and compatible(g[0],c) and c.trace_id])
        if c.parent_request_id and config.propagated_parent_requests:
            options.append([g for g in request_ids.get(c.parent_request_id,[]) if g!=child and compatible(g[0],c)])
        if not options:
            continue
        if all(len(o)==1 for o in options) and all(o[0]==options[0][0] for o in options):
            parent=options[0][0]
            if ids(parent) in reused:
                issue("reused_parent_identity",(parent,child));continue
            # Conflicting declared business identities forbid a cross-root dependency.
            av,bv=business_value(parent[0],config),business_value(c,config)
            if av and bv and av!=bv:
                issue("conflicting_business_identifiers",(parent,child))
            else:
                edge(parent,child,"parent_call","unique_explicit_parent")
        else:
            issue("ambiguous_or_missing_parent",[child]+[g for o in options for g in o])
    # Remove every edge participating in a directed parent cycle, not an arbitrary winner.
    parent_edges=[e for e in edges if e.relation=="parent_call"]
    def reaches(start,target):
        todo=[start];seen=set()
        while todo:
            node=todo.pop()
            if node==target:return True
            if node in seen:continue
            seen.add(node);todo.extend(e.target for e in parent_edges if e.source==node)
        return False
    cyclic={e.id for e in parent_edges if reaches(e.target,e.source)}
    for e in parent_edges:
        if e.id in cyclic:
            issue("cyclic_parent_relationship",[g for g in groups if node_ids[ids(g)] in (e.source,e.target)])
    edges=[e for e in edges if e.id not in cyclic]
    # Missing identifiers cannot act as a bridge between conflicting known traces.
    adjacency=defaultdict(set)
    for e in edges:
        adjacency[e.source].add(e.target);adjacency[e.target].add(e.source)
    remaining=set(adjacency)
    contested=set()
    while remaining:
        todo=[min(remaining)];component=set()
        while todo:
            current=todo.pop()
            if current in component:continue
            component.add(current);todo.extend(adjacency[current]-component)
        remaining-=component
        members=[g for g in groups if node_ids[ids(g)] in component]
        if len({g[0].trace_id for g in members}-{None})>1:
            issue("conflicting_trace_component",members)
            contested|={e.id for e in edges if e.source in component and e.relation=="parent_call"}
    edges=[e for e in edges if e.id not in contested]
    if config.business_pointer and config.candidate_rules:
        for child in requests:
            c=child[0]
            if ids(child) in reused or c.parent_span_id or c.parent_request_id or not c.timestamp:
                continue
            candidates=[]
            for parent in requests:
                a=parent[0]
                if ids(parent) in reused:continue
                if parent==child or not compatible(a,c) or not a.timestamp or not a.http or not c.http:continue
                av,bv=business_value(a,config),business_value(c,config)
                if not av or av!=bv:continue
                if abs((instant(c.timestamp)-instant(a.timestamp)).total_seconds())>config.candidate_window_seconds:continue
                if any((a.service,a.http.method,a.http.path,c.service,c.http.method,c.http.path)==
                    (r.source_service,r.source_method,r.source_path,r.target_service,r.target_method,r.target_path) for r in config.candidate_rules):
                    candidates.append(parent)
            if len(candidates)==1:
                edge(candidates[0],child,"inferred_association","unique_configured_business_candidate","inferred")
            elif candidates:
                issue("multiple_business_candidates",[child]+candidates)
    # Membership collisions are visible even when individual within-root links are sound.
    trace_groups=defaultdict(list)
    for g in requests:
        if g[0].trace_id:trace_groups[(partition(g[0]),g[0].trace_id)].append(g)
    for gs in trace_groups.values():
        roots=[g for g in gs if not g[0].parent_span_id and not g[0].parent_request_id and (g[0].span_id or g[0].request_id)]
        values={business_value(g[0],config) for g in gs}-{None}
        retry_roots = roots and all(g[0].attempt is not None for g in roots) and len({g[0].attempt for g in roots}) == len(roots) and len({(g[0].service, g[0].http.method if g[0].http else None, g[0].http.path if g[0].http else None) for g in roots}) == 1
        if (len(roots)>1 and not retry_roots) or len(values)>1:
            issue("ambiguous_reused_trace",gs)
    unique={identity(u.model_dump(mode="json")):u for u in unresolved}
    return InvestigationGraph(nodes=tuple(sorted(nodes,key=lambda n:(n.timestamp is None,n.timestamp or "",n.id))),
        edges=tuple(sorted(edges,key=lambda e:e.id)), unresolved_links=tuple(unique[k] for k in sorted(unique)))


def select(events, selector, config, graph=None):
    scoped=[e for e in events if e.environment==selector.environment and e.event_type!="example"]
    # Unknown environments are only selectable by individual event, never globally joined.
    if selector.environment is None and selector.identifier_namespace!="event_id":
        return []
    def matches(e):
        ns=selector.identifier_namespace
        if ns=="trace_id":return e.trace_id==selector.identifier_value
        if ns=="event_id":return e.id==selector.identifier_value
        if ns.startswith("request_id:"):
            return e.service==ns[len("request_id:"):] and e.request_id==selector.identifier_value
        if ns=="business:"+config.business_namespace:return business_value(e,config)==selector.identifier_value
        return False
    selected={e.id for e in scoped if matches(e)}
    if selector.environment is None:
        selected_partition={partition(e) for e in scoped if e.id in selected}
        scoped=[e for e in scoped if partition(e) in selected_partition]
    if selector.start or selector.end:
        scoped=[e for e in scoped if e.timestamp and (not selector.start or instant(e.timestamp)>=instant(selector.start)) and
                (not selector.end or instant(e.timestamp)<=instant(selector.end))]
        selected&={e.id for e in scoped}
    # Explicit connected evidence can recover membership without trace IDs. Never
    # expand through inferred edges or cross conflicting trace identifiers.
    graph=graph if graph is not None and not selector.start and not selector.end else reconstruct(scoped,config)
    node_events={n.id:set(n.event_ids) for n in graph.nodes}
    allowed={e.id for e in scoped}
    changed=True
    while changed:
        before=len(selected)
        for edge in graph.edges:
            if edge.certainty!="confirmed":continue
            group=node_events[edge.source]|node_events[edge.target]
            if not group<=allowed:continue
            if group&selected:selected|=group
        changed=len(selected)!=before
    return sorted((e for e in scoped if e.id in selected),key=lambda e:e.id)


def catalog(events, case_id, revision, config):
    graph=reconstruct(events,config)
    selectors={}
    for e in events:
        if e.event_type=="example":continue
        pairs=[("event_id",e.id)]
        if e.environment is not None:
            if e.trace_id:pairs=[("trace_id",e.trace_id)]
            elif e.request_id and e.service:pairs=[("request_id:"+e.service,e.request_id)]
            if business_value(e,config):pairs.append(("business:"+config.business_namespace,business_value(e,config)))
        for ns,value in pairs:
            s=TransactionSelector(environment=e.environment,identifier_namespace=ns,identifier_value=value)
            selectors[identity(s.model_dump(mode="json"))]=s
    entries=[];unassigned=[]
    for key,s in sorted(selectors.items()):
        chosen=select(events,s,config,graph);chosen_ids={e.id for e in chosen}
        reasons=tuple(sorted({u.reason for u in graph.unresolved_links if chosen_ids.intersection(u.event_ids)}))
        entries.append(TransactionEntry(selector=s,event_ids=tuple(e.id for e in chosen),ambiguous=bool(reasons),reasons=reasons))
        if s.identifier_namespace=="event_id" and len(chosen)==1:unassigned.extend(e.id for e in chosen)
    return TransactionCatalog(investigation_id=case_id,revision=revision,entries=tuple(entries),
        unassigned_event_ids=tuple(sorted(set(unassigned))),excluded_example_ids=tuple(sorted(e.id for e in events if e.event_type=="example")))


def safe_label(value):
    # Visible ASCII codepoint escapes cannot be decoded into HTML by a renderer.
    return "".join(c if c.isascii() and (c.isalnum() or c in " /._-:") else f" u{ord(c):04x} " for c in value[:120])


def mermaid(graph):
    lines=["flowchart LR"]
    for n in graph.nodes:
        lines.append(f'  {n.id}["{safe_label(n.label)}"]')
    for e in graph.edges:
        arrow="-.->" if e.certainty=="inferred" else "-->"
        lines.append(f'  {e.source} {arrow}|"{e.certainty}: {e.relation}"| {e.target}')
    return "\n".join(lines)
