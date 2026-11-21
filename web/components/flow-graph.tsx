"use client";
import { useEffect, useMemo, useRef } from "react";
import { ReactFlow, Background, Controls, MarkerType, Position, type Node, type Edge, type ReactFlowInstance } from "@xyflow/react";
import type { AnalysisResult, EvidenceSelection } from "../lib/transport";
export function FlowGraph({ result, onInspect }: {result:AnalysisResult;onInspect:(selection:EvidenceSelection)=>void}) {
  const container=useRef<HTMLDivElement>(null);
  const instance=useRef<ReactFlowInstance | null>(null);
  useEffect(()=>{
    let frame=0;
    const observer=new ResizeObserver(()=>{
      cancelAnimationFrame(frame);
      frame=requestAnimationFrame(()=>{ frame=requestAnimationFrame(()=>void instance.current?.fitView({padding:0.16,maxZoom:1,duration:0})); });
    });
    if(container.current)observer.observe(container.current);
    return ()=>{observer.disconnect();cancelAnimationFrame(frame);};
  },[]);
  const {nodes,edges}=useMemo(()=>{
    const services=[...new Set(result.graph.nodes.map(n=>n.service))].sort((a,b)=>(a||"").localeCompare(b||""));
    const rows=new Map<string|null,number>();
    // Presentation order only; edges and membership remain exactly as supplied.
    const ordered=[...result.graph.nodes].sort((a,b)=>(a.timestamp||"~").localeCompare(b.timestamp||"~")||a.label.localeCompare(b.label)||a.id.localeCompare(b.id));
    const nodes:Node[]=ordered.map(node=>{
      const row=rows.get(node.service)||0;rows.set(node.service,row+1);
      const findings=result.findings.filter(f=>f.affected_event_ids.some(id=>node.event_ids.includes(id)));
      return {id:node.id,position:{x:services.indexOf(node.service)*310,y:row*145+(node.lane==="unordered"?35:0)},
        data:{label:<div className="graph-label"><strong>{node.service||"Unbound service"}</strong><span>{node.label}</span><small>{node.lane==="unordered"?"Time unavailable":node.timestamp}{findings.length?` · ${findings.length} finding(s)`:""}</small></div>},
        sourcePosition:Position.Right,targetPosition:Position.Left,ariaLabel:`Observed event: ${node.label}`,className:findings.some(f=>f.category==="contract_violation"||f.category==="observed_failure")?"event-node event-with-finding":"event-node",style:{width:245}};
    });
    const edges:Edge[]=result.graph.edges.map(edge=>({id:edge.id,source:edge.source,target:edge.target,label:edge.relation.replaceAll("_"," "),
      ariaLabel:`${edge.certainty} ${edge.relation}`,type:"smoothstep",markerEnd:{type:MarkerType.ArrowClosed,color:edge.certainty==="inferred"?"#e5bb72":"#8ea9ca"},
      style:{stroke:edge.certainty==="inferred"?"#e5bb72":"#8ea9ca",strokeWidth:2,strokeDasharray:edge.certainty==="inferred"?"6 5":undefined},labelStyle:{fill:"#d6e1ef",fontSize:11},labelBgStyle:{fill:"#182332"},labelBgPadding:[5,4]}));
    return {nodes,edges};
  },[result]);
  return <div ref={container} className="graph" aria-label="Observed transaction graph">
    <ReactFlow onInit={flow=>{instance.current=flow;}} key={result.analysis_id} nodes={nodes} edges={edges} fitView fitViewOptions={{padding:0.16,maxZoom:1}} minZoom={0.15} maxZoom={1.5} nodesDraggable={false} nodesConnectable={false} edgesReconnectable={false} deleteKeyCode={null} colorMode="dark"
      onNodeClick={(_,node)=>{const actual=result.graph.nodes.find(n=>n.id===node.id)!;onInspect({role:"Observed evidence",label:actual.label,ids:actual.evidence_ids});}}
      onEdgeClick={(_,edge)=>{const actual=result.graph.edges.find(e=>e.id===edge.id)!;onInspect({role:"Relationship evidence",label:`${actual.certainty}: ${actual.reason_code}`,ids:actual.supporting_evidence_ids});}}>
      <Background color="#34445a" gap={24} size={1}/><Controls showInteractive={false}/>
    </ReactFlow>
  </div>;
}
