import React from 'react';
import {recordedEvidence} from './recorded-evidence';
import {AbsoluteFill,CanvasImage,Interactive,interpolate,useCurrentFrame} from 'remotion';
type Props={title:string;chapter:string;image:string;mode:string};
const ShotContent:React.FC<Props>=({title,chapter,image,mode})=>{
 const frame=useCurrentFrame();const cover=mode==='close';
 return <AbsoluteFill style={{backgroundColor:'#09111d',color:'#eef4fc',fontFamily:'Segoe UI, Arial, sans-serif'}}>
  {!cover&&<div style={{position:'absolute',left:90,top:54,fontSize:25,fontWeight:600,letterSpacing:2,color:'#83b4ff'}}>{chapter}</div>}
  <Interactive.H1 name="Scene headline" style={{position:'absolute',left:90,top:cover?235:100,margin:0,fontSize:cover?104:62,fontWeight:600,letterSpacing:-2,opacity:interpolate(frame,[0,9],[0,1],{extrapolateRight:'clamp'})}}>{title}</Interactive.H1>
  {!cover&&<div style={{position:'absolute',left:90,top:210,width:1740,height:660,overflow:'hidden',border:'1px solid #34465e',borderRadius:10,backgroundColor:'#0b111c'}}>
   <CanvasImage src={image} style={{position:'absolute',width:mode==='right'?2600:1740,height:'auto',left:mode==='right'?-860:0,top:mode==='right'?-100:mode==='inventory'?-300:mode==='understand'?interpolate(frame,[0,450],[0,-300],{extrapolateRight:'clamp'}):mode==='full'?-230:0}}/>
  </div>}
  {mode==='report'&&<div style={{position:'absolute',left:150,top:330,width:900,padding:44,backgroundColor:'#102030',border:'1px solid #5b7b9c',borderRadius:12}}>
   <div style={{fontSize:23,color:'#9babbe',letterSpacing:1}}>RECORDED HARNESS RESULT  /  EDITORIAL SUMMARY</div>
   <div style={{fontSize:39,marginTop:26}}>D01: {recordedEvidence.D01.status} / {recordedEvidence.D01.scope}</div>
   <div style={{fontSize:39,marginTop:20,color:'#a5d9bd'}}>D02: {recordedEvidence.D02.status} / {recordedEvidence.D02.scope}</div>
   <div style={{fontSize:28,lineHeight:1.5,marginTop:26}}>The UI retains <code>not_tested / schema_only</code>.<br/>Executed assertions live in the separate run report.</div>
  </div>}
  {mode==='tools'&&<div style={{position:'absolute',left:140,top:270,width:820,padding:40,backgroundColor:'#102030',border:'1px solid #5b7b9c',borderRadius:12}}>
   <div style={{fontSize:23,color:'#9babbe'}}>OFFICIAL PYTHON SDK  /  STDIO TOOL CALLS</div>
   <div style={{fontFamily:'Consolas, monospace',fontSize:44,lineHeight:1.8,marginTop:15}}>load_investigation<br/>investigate_failure<br/>get_evidence</div>
   <div style={{fontSize:27,color:'#a5d9bd',marginTop:20}}>Same revision. Same facts. Same evidence.</div>
  </div>}
  {cover&&<>
   <Interactive.Div name="Product tagline" style={{position:'absolute',left:95,top:390,fontSize:58,fontWeight:500,color:'#83b4ff'}}>Trace it. Understand it. Fix it.</Interactive.Div>
   <Interactive.Div name="Product description" style={{position:'absolute',left:95,top:530,fontSize:36,color:'#bcc9d8'}}>Evidence-driven API investigation</Interactive.Div>
   <Interactive.Div name="Product interfaces" style={{position:'absolute',left:95,top:595,fontSize:32,color:'#bcc9d8'}}>MCP + standalone workspace</Interactive.Div>
   <Interactive.Div name="Product audience" style={{position:'absolute',left:95,top:670,fontSize:28,color:'#9babbe'}}>For developers and integration analysts</Interactive.Div>
  </>}
 </AbsoluteFill>;
};
export const Shot=Interactive.create({Component:ShotContent,layout:'absolute-fill',schema:{title:{type:'string',default:''},chapter:{type:'string',default:''},image:{type:'asset',default:''},mode:{type:'string',default:'full'}}});
