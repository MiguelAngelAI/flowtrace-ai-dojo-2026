import Ajv from "ajv";
import canonical from "./schema.json" with { type: "json" };
const ajv = new Ajv({ strict: false, allErrors: false });
const ref = (name: string) => ({ $ref: `#/$defs/${name}` });
const string = { type: "string" };
const number = { type: "integer", minimum: 0 };
const strings = { type: "array", items: string };
const nullable = { anyOf: [string, { type: "null" }] };
const array = (items: object) => ({ type: "array", items });
const object = (properties: Record<string, object>, required = Object.keys(properties)) => ({ type: "object", properties, required });
const identity = { investigation_id: string, revision: number };
const source = object({id:string,display_name:string,kind:string,service:nullable,environment:nullable,api_version:nullable,original_sha256:string,sanitized_sha256:string,accepted:number,rejected:number,redacted_paths:strings,diagnostics:array(object({locator:string,code:string}))});
const operation = object({id:string,source_id:string,service:string,environment:string,api_version:string,method:string,path_template:string,operation:{type:"object"},locator:string,coverage:string,unsupported_schema_keywords:strings,warnings:strings,source_evidence:ref("EvidenceRef")});
const page = { ...identity, next_cursor:nullable, truncated:{type:"boolean"} };
const operations = object({...page,operations:array(operation)});
const transactions = object({...page,transactions:array(ref("TransactionEntry")),unassigned_count:number,excluded_example_count:number});
const metadata = { ...identity,id:string,name:string,description:nullable,created_at:string };
const cases = object({...metadata,sources:array(source),selections:array(object({binding:strings,source_id:nullable,mode:{enum:["automatic","explicit","unresolved"]}})),event_count:number,operation_count:number,warnings:strings,coverage:string,truncated:{type:"boolean"},operations,transactions});
const evidence = object({...identity,evidence:array(object({reference:ref("EvidenceRef"),excerpt:{},origin:object({json_pointer:string,line:number},["json_pointer"]),redacted_paths:strings,trust:string})),truncated:{type:"boolean"}});
const imported = object({...identity,accepted:number,rejected:number,idempotent:{type:"boolean"},sources:array(source),warnings:strings});
const make = (schema: object) => ajv.compile({$defs:canonical.$defs,...schema});
const checks = { case:make(cases),created:make(object(metadata)),operations:make(operations),transactions:make(transactions),evidence:make(evidence),imported:make(imported),analysis:make(ref("AnalysisResult")) };
/** Validate transport shape, never compute an investigation conclusion. */
export function validateResponse(path:string,method:string,data:unknown): boolean {
 const route=path.split("?")[0];
 const kind=route.endsWith("/analyses")?"analysis":route.endsWith("/evidence")?"evidence":route.endsWith("/imports")?"imported":route.endsWith("/operations")?"operations":route.endsWith("/transactions")?"transactions":method==="POST"?"created":"case";
 return checks[kind](data);
}
