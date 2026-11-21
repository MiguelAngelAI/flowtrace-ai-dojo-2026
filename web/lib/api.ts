import { validateResponse } from "./response-validation.ts";
import { parseEvidence } from "./evidence-format.ts";
import type { Envelope } from "./generated.ts";
const BACKEND = "http://127.0.0.1:8000/api/v1";
const messages: Record<string, string> = {
  FORBIDDEN: "Access denied. Check your local session token and use the loopback workspace.",
  NOT_FOUND: "This case, revision or evidence is unavailable. Refresh the case and select again.",
  REVISION_CONFLICT: "The case changed. Refresh to its current revision before importing again.",
  LIMIT_EXCEEDED: "Input exceeds the supported limit. Use fewer files or a narrower transaction.",
  INVALID_INPUT: "The request was rejected. Check the file format, mapping and selection.",
  INVALID_SELECTION: "Contract selection is invalid for this case and binding. Refresh and select an available source.",
  INVALID_CONTRACT: "The contract is invalid or unsupported. Check the JSON OpenAPI document.",
  UNSUPPORTED_FORMAT: "This format is unsupported. Use JSON or JSONL with the documented mapping.",
  BUSY: "The local backend is busy. Try again.",
  INTERNAL_ERROR: "The backend could not complete this request. Try again or inspect local diagnostics.",
  BACKEND_ERROR: "The backend returned an unexpected response. Try again.",
  UNAVAILABLE: "Cannot reach the local backend. Start it on 127.0.0.1:8000 and try again.",
  RESPONSE_MISMATCH: "The response belongs to a different case or revision. Refresh and select again.",
  INVALID_PATH: "Invalid local API request.",
};
export class ApiError extends Error {
  code: string;
  constructor(code: string) { super(messages[code] || messages.BACKEND_ERROR); this.name = "ApiError"; this.code = code; }
}
export function errorText(error: unknown) { return error instanceof ApiError ? error.message : messages.BACKEND_ERROR; }
export async function request<T>(token: string, path: string, init: RequestInit = {}, expected?: { id: string; revision?: number }): Promise<T> {
  if (!/^\/investigations(?:[/?]|$)/.test(path) || path.includes("..") || path.includes("\\")) throw new ApiError("INVALID_PATH");
  let response: Response;
  try {
    response = await fetch(BACKEND + path, { ...init, cache: "no-store", credentials: "omit", redirect: "error", headers: { ...init.headers, Authorization: `Bearer ${token}` } });
  } catch (error) {
    if (init.signal?.aborted) throw error;
    throw new ApiError("UNAVAILABLE");
  }
  let body: Envelope; let raw: string;
  try { raw = await response.text(); body = JSON.parse(raw); } catch { throw new ApiError("BACKEND_ERROR"); }
  if (!response.ok || body?.error) throw new ApiError(body?.error && Object.hasOwn(messages, body.error) ? body.error : "BACKEND_ERROR");
  if (body?.schema_version !== "1.0" || body.data == null) throw new ApiError("BACKEND_ERROR");
  if (expected && (body.investigation_id !== expected.id || (expected.revision !== undefined && body.revision !== expected.revision))) throw new ApiError("RESPONSE_MISMATCH");
  if (!validateResponse(path, init.method || "GET", body.data)) throw new ApiError("BACKEND_ERROR");
  const data = body.data as Record<string, unknown>;
  if (data.investigation_id !== body.investigation_id || data.revision !== body.revision || ("id" in data && data.id !== body.investigation_id)) throw new ApiError("RESPONSE_MISMATCH");
  if (path.endsWith("/analyses")) {
    const sent = JSON.parse(String(init.body)).selector;
    const got = data.selector as Record<string, unknown>;
    if (["environment", "identifier_namespace", "identifier_value", "start", "end"].some(key => (sent[key] ?? null) !== (got[key] ?? null))) throw new ApiError("RESPONSE_MISMATCH");
  }
  if (path.includes("/evidence?")) {
    // The regular parse above validates metadata. Replace only excerpts with exact numeric tokens.
    const exact = parseEvidence(raw!) as { data: { evidence: { excerpt: unknown }[] } };
    (data.evidence as { excerpt: unknown }[]).forEach((item,index) => { item.excerpt = exact.data.evidence[index].excerpt; });
  }
  return data as T;
}
export const jsonPost = (data: unknown, signal?: AbortSignal): RequestInit => ({ method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data), signal });
