/** T04 dictionary transport projections. Domain fields import generated Pydantic types.
 * Browser integration checks these projections against actual REST responses. */
import type { EvidenceRef, TransactionEntry, FileEntry } from "./generated";
export type { AnalysisResult, ReasoningFinding, GraphNode, GraphEdge, TransactionEntry, EvidenceRef, TransactionSelector, ImportManifest } from "./generated";
export interface Source {
 id: string; display_name: string; kind: FileEntry["kind"]; service: string | null; environment: string | null; api_version: string | null;
 original_sha256: string; sanitized_sha256: string; accepted: number; rejected: number;
 diagnostics: { locator: string; code: string }[]; redacted_paths: string[];
}
export interface Operation {
 id: string; source_id: string; service: string; environment: string; api_version: string; method: string; path_template: string;
 operation: unknown; locator: string; coverage: string; unsupported_schema_keywords: string[]; warnings: string[]; source_evidence: EvidenceRef;
}
export interface PageBase { investigation_id: string; revision: number; next_cursor: string | null; truncated: boolean }
export interface OperationsPage extends PageBase { operations: Operation[] }
export interface TransactionsPage extends PageBase { transactions: TransactionEntry[]; unassigned_count: number; excluded_example_count: number }
export interface CaseData {
 id: string; investigation_id: string; revision: number; name: string; description: string | null; created_at: string;
 sources: Source[]; selections: { binding: string[]; source_id: string | null; mode: "automatic" | "explicit" | "unresolved" }[];
 event_count: number; operation_count: number; warnings: string[]; coverage: string; truncated: boolean;
 operations: OperationsPage; transactions: TransactionsPage;
}
export interface ImportResult { investigation_id: string; revision: number; accepted: number; rejected: number; idempotent: boolean; sources: Source[]; warnings: string[] }
export interface EvidenceItem { reference: EvidenceRef; excerpt: unknown; origin: { json_pointer: string; line?: number }; redacted_paths: string[]; trust: string }
export interface EvidenceResult { investigation_id: string; revision: number; evidence: EvidenceItem[]; truncated: boolean }
export interface EvidenceSelection { role: "Observed evidence" | "Contract expectation" | "Workflow expectation" | "Relationship evidence" | "Referenced evidence"; label: string; ids: string[] }
