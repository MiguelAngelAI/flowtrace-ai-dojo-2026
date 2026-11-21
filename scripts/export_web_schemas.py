"""Export canonical DTO definitions only. Does not access evidence or databases."""
import json
from flowtrace.domain.models import Model
from flowtrace.domain.transactions import AnalysisResult, TransactionEntry
from flowtrace.domain.transport import Envelope, AnalysisRequest
from flowtrace.domain.intake import ImportManifest, CreateCase
class WebContracts(Model):
    analysis: AnalysisResult
    transaction: TransactionEntry
    envelope: Envelope
    analysis_request: AnalysisRequest
    manifest: ImportManifest
    create_case: CreateCase
print(json.dumps(WebContracts.model_json_schema(), sort_keys=True, indent=2))
