# FlowTrace AI — planning preview

**T08 event update, 2026-11-21:** two reset browser/SDK rehearsals pass against the unchanged T07 release. Local deliverables include 18 authentic screenshots, two raw recordings, a narrated 1080p product video and an editable eight-slide pitch. See [demo evidence, assets and limitations](docs/T08_DEMO_READINESS.md). Human spoken rehearsal remains NOT RUN; T09 and publication have not started. Older notices below are historical snapshots.

**T07 event update, 2026-11-21:** local P0 release gates pass with 299 backend tests, 8 frontend unit tests, 25 actual Chromium tests, clean locked setup, security corrections and measured performance. See [release results and limits](docs/T07_RELEASE_READINESS.md). Main remains unchanged. Public deployment/submission and T08/T09 are not started; older notices below are historical snapshots.

**T06 event update, 2026-11-21:** the bundled Orders, Payments and Inventory services now execute failing and corrected ASGI runs, import actual captures through REST, and produce a separate sandbox verification report. Real MCP and Chromium checks preserve evidence parity and imported `not_tested` semantics. See [execution, verification and limits](docs/T06_EXECUTED_DEMO.md). Main is unchanged; T07 has not started. Older notices below are historical snapshots.

**T05 event update, 2026-11-21:** the standalone Next.js workspace consumes the shared REST engine with import, transaction graph, findings, exact evidence and Understand It. See [setup, real browser verification and limitations](docs/T05_WORKSPACE.md). Main remains unchanged. T06 has not started; older notices below are historical snapshots.

**T04 event update:** shared REST and exactly three official-SDK stdio tools are implemented and tested against a fixed authenticated local backend. See [configuration, verification and limitations](docs/T04_INTERFACES.md). T05 has not started; main remains unchanged. Earlier notices below are dated snapshots.

**T03 event branch:** deterministic transaction catalog/reconstruction, explicit and inferred relationships, conditional workflows, evidence-backed graph, safe Mermaid and Technical explanations are implemented in the shared Python service. See [semantics](docs/T03_TRANSACTIONS.md) and [actual verification](docs/T03_VERIFICATION.md). No T04 transport/UI work or publication is included.

**T02 event branch:** JSON/JSONL intake, redaction, immutable SQLite revisions and guarded local REST retrieval are implemented and tested. See [setup and mapping](docs/T02_INTAKE.md) and [executed checks](docs/T02_VERIFICATION.md). Main is unchanged; no transaction graph, product MCP tools or UI are claimed.

**Competitive branch update, 2026-11-20:** T01 now provides a tested deterministic OpenAPI body-validation foundation. See [setup, acceptance evidence and limits](docs/T01_FOUNDATION_RECORD.md). Main remains the published documentation baseline; the historical planning status below does not describe this event branch. No complete application or executed integration fix is claimed.

**T00.6 publication candidate:** this is an independent snapshot of the approved T00.5 documents, with one clean initial commit and no original Git history. Prior T01 work remains disclosed. Read [PUBLIC_BASELINE.md](PUBLIC_BASELINE.md) for provenance, the exact publication inventory and the current publication/event-development procedure. Nothing has been published.

**Trace it. Understand it. Fix it.**

FlowTrace AI is a temporary name for a planned API and integration investigation platform. It aims to help technical support analysts, integration engineers, developers and QA connect exported logs, API contracts and transaction evidence into an understandable investigation.

**Current maturity: documentation only on `main`.** There is no installable application, running MCP server, web workspace or demo in this branch or its history. This repository describes intended behavior; it is not a finished product.

## Intended experience

- **Trace it:** identify API operations and reconstruct supported transaction relationships without inventing missing hops.
- **Understand it:** compare observed behavior with explicit expectations, explain why a discrepancy matters, and distinguish facts, hypotheses and unknowns. Accessible explanations with inspectable evidence are central to the design.
- **Fix it:** recommend the next diagnostic step and help reproduce a problem safely. A correction is verified only within the scope of an actually executed test.

The planned architecture shares one Python Investigation Engine and SQLite store behind FastAPI. A standalone Next.js workspace and an MCP adapter consume the same results. P0 targets JSON/JSONL evidence, a bounded OpenAPI validation profile, transaction graphs and cited findings. Repository discovery, richer explanation levels and request generation are optional later work. Production execution and automatic changes are outside the MVP.

## Hackathon and prior work

Planning assumes November 20, 2026 at 09:00 through November 22 at 23:59, **America/Costa_Rica (UTC−06:00)**. Exact organizer rules and submission requirements remain subject to confirmation; see the [submission checklist](docs/SUBMISSION_REQUIREMENTS.md).

T00 planning and release preparation occurred before the event. A T01 prototype was also developed locally on November 16 and remains preserved separately, including pending corrections. It is absent from `main`, but that does not erase its existence or make earlier work eligible as new event work. See the [progress/disclosure record](HACKATHON_PROGRESS.md). No final competitive baseline has been recorded yet.

| Planned day | Dependency-ordered objective |
|---|---|
| Friday 20 | Capture the baseline, establish and validate T01 in the event branch, then T02 persisted intake and T03 correlation |
| Saturday 21 | T04 REST/MCP, T05 visual workspace and T06 executed synthetic demo |
| Sunday 22 | T07 release gates, optional improvements only if ready, T08 rehearsal and T09 packaging |

## Follow the work

Start with the [PRD](docs/PRD.md), [MVP scope](docs/MVP_SCOPE.md), [architecture](docs/ARCHITECTURE.md) and [engine specification](docs/INVESTIGATION_ENGINE.md). The [roadmap](docs/ROADMAP.md) defines task contracts; the [runbook](docs/HACKATHON_RUNBOOK.md), [task queue](docs/CODEX_TASK_QUEUE.md) and [baseline procedure](docs/HACKATHON_BASELINE_PROCEDURE.md) guide execution. Review [demo scenarios](docs/DEMO_SCENARIOS.md), [commercial hypotheses](docs/PRODUCT_POSITIONING.md) and [repository instructions](AGENTS.md) for boundaries.

Future progress will be recorded with actual commits, tests and limitations. Once publication is approved, follow this repository's commits and progress log. No public release, Marketplace listing or submission is claimed. **No license has been selected or granted by this preparation; public visibility must not be presented as an open-source license.**
