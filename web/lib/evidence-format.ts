import { parse, stringify } from "lossless-json";
/** Keep JSON numeric tokens exact, including values JavaScript cannot represent. */
export const parseEvidence = (text: string): unknown => parse(text);
export const formatExcerpt = (value: unknown): string => stringify(value, undefined, 2) || "null";
export const pointerLabel = (pointer: string) => pointer === "" ? '(document root, pointer "")' : pointer;
export function sourceRole(kind?: string): string {
  if (kind === "openapi_json") return "Contract expectation";
  if (kind === "workflow_json") return "Workflow expectation";
  if (kind === "http_example_json") return "Example evidence (not observed traffic)";
  if (kind === "events_json" || kind === "events_jsonl") return "Observed evidence";
  return "Source role unavailable";
}
