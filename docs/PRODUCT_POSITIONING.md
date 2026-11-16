# Product Positioning and Commercial Hypotheses

Status: research-informed hypotheses as of 2026-11-15, not validated demand, revenue, or product capability. FlowTrace AI is a placeholder brand; name/trademark and license decisions remain open.

## Positioning

For support and integration engineers investigating a failed API transaction from scattered exports, FlowTrace provides a local case workspace that connects observed requests to explicit expectations and inspectable evidence. The same structured investigation can be used from a visual UI or a compatible AI client through MCP.

The proposed wedge is a narrow, explainable support workflow: import a small bundle, identify a contract discrepancy, understand its significance, preserve uncertainty, and hand off a reproducible test. “Evidence-linked and approachable across expertise levels” is a product hypothesis to validate, not an exclusive technological claim.

## Buyer, user and jobs-to-be-done

Primary buyer: support engineering manager or engineering lead at a small B2B SaaS/API vendor. Primary daily user: L2/L3 support or integration engineer. Secondary users: QA and developers receiving escalations. L1 users benefit from plain-language interpretation after the technical workflow is reliable.

Jobs:

- “When a customer says an integration failed, help me identify the first defensible discrepancy without manually assembling a narrative from five tools.”
- “When escalating to engineering, give me the exact request, relevant constraint, uncertainty, and next test.”
- “When someone says it is fixed, show which execution supports that statement and what it actually tested.”
- “When the logs are incomplete, tell me what evidence to request instead of presenting a confident guess.”

The likely initial buyer has recurring external-integration investigations, access to sanitized evidence, and incomplete shared telemetry. Organizations already satisfied with deeply integrated observability automation may have little reason to adopt another tool.

## Competing alternatives and honest differentiation

Official sources reviewed during T00 are linked below. Product capabilities evolve; these are category comparisons, not exhaustive competitive benchmarks.

| Alternative | Existing strength | Proposed FlowTrace focus and adoption risk |
|---|---|---|
| AI coding assistants | Repository understanding, code/test generation, and agent-driven changes. [GitHub's documentation](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github) describes repository questions, planning, edits, review, and connected MCP context. | A persisted investigation schema with explicit observations/expectations/unknowns, accessible to support users outside an editor. Assistants can build similar workflows; MCP is a distribution interface, not a moat. |
| Postman | API definition, testing, mocking and automated workflows; its [product page](https://www.postman.com/product/) also describes AI features and MCP support. | Focus on evidence imported from a failed multi-service transaction and teaching the discrepancy. Export to existing API tools may be more useful than replacing them. Do not claim Postman lacks AI, tests, or investigations. |
| Observability and AI incident platforms | Native telemetry correlation, production context and operational workflows. [Datadog's investigation documentation](https://docs.datadoghq.com/error_tracking/bits_investigation/) includes likely root cause, evidence and inconclusive outcomes; its [MCP tool catalog](https://docs.datadoghq.com/mcp_server/tools/) exposes investigation tools. | Local, bounded, cross-source exported cases without requiring a full telemetry rollout. This reduces integration requirements but loses live context and scale. Evidence-backed AI investigation is already a competitive category. |
| Manual logs + spreadsheet + cURL | Flexible, familiar, no new tool purchase | Repeatable evidence linkage and explicit uncertainty may save handoff work. Users may reasonably prefer existing scripts unless setup cost is low. |

No claim that FlowTrace is first, unique, better at general debugging, or more accurate than those products has been established. Differentiation should be measured on the target workflow, not asserted from a feature matrix.

## Product packaging hypotheses

Start with a local, single-user package: engine, visual workspace, MCP adapter, synthetic examples and setup guide. Customer data stays local in this operating mode; if the user passes results to a cloud AI client, that client's data-handling policies also apply. Do not market universal privacy simply because the engine is local.

Potential packaging after validation:

| Offer | Price hypothesis in USD | Scope and validation question |
|---|---|---|
| Hackathon/community preview | Free | Synthetic sample, local manual import and evaluation. Distribution/license terms still need a decision. Can a user reach useful evidence in 15 minutes? |
| Individual local edition | $19–39 per user/month | More supported import profiles, reusable investigation templates and exports after implementation. Does recurring support use justify a subscription? |
| Assisted team pilot | $250–500/month for up to five users, time-limited trial | Local deployment assistance and a bounded onboarding allowance; no implied SaaS, SSO or tenancy. Is the saved escalation effort worth the purchase and support cost? |

These are proposed experiments, not published offers or validated revenue. Avoid offering unlimited support or unlimited hosted model usage. P0 inference cost belongs to the user's chosen MCP client; no hosted model margin is assumed. Review support hours, onboarding effort, maintenance and security obligations before setting actual prices. Do not implement billing during the hackathon.

## Distribution through Dojo

Target Dojo Marketplace as the initial discovery and demonstration channel, as requested. The [Dojo site](https://www.trydojo.io/) publicly presents a marketplace and hackathon program; T00 did not verify a third-party MCP listing format, seller eligibility, payment flow, fee schedule or approval process. Treat those as outstanding distribution dependencies.

Prepare a reviewer-ready package: five-minute video, local installation instructions, sanitized sample bundle, supported-input matrix, explanation of AI-client data boundaries and a truthful pre-event/event work record. Confirm whether the marketplace accepts this type of product and which artifacts are required. If it does not, use the hackathon showcase or another organizer-approved delivery format; do not invent a Marketplace integration or acceptance.

T00 does not authorize public listing, contact with buyers, submission, push or deployment. Future task execution can prepare those materials; actual external publication requires user authorization.

## Validation plan and stop signals

| Assumption | Experiment | Proposed gate / stop signal |
|---|---|---|
| Exported evidence is accessible | Five support/integration interviews with sanitized examples | If fewer than three can supply usable evidence, prioritize safer import/onboarding or change the segment |
| The supported formats cover useful cases | Run at least five independently sourced sanitized cases | Record supported checks and failure reasons; do not hide cases that need unsupported schemas |
| Evidence explanations improve comprehension | Ask users to identify observed fact, expectation, and uncertainty before/after the tool | At least four of five correctly distinguish all three in the supported demo; otherwise fix the experience |
| Investigation time improves | Have users investigate comparable cases manually and with the tool; counterbalance order | Report raw times and errors; small pilot is directional evidence, not a statistically proven speedup |
| Users return and consider paying | Two-week pilot with actual recurring cases | Target two repeat users and two concrete paid-pilot discussions; revise pricing/segment if absent |
| Local setup is acceptable | Observe cold install on users' machines | Target useful result within 15 minutes after prerequisites; repeated installation failure argues for packaging improvements |
| Dojo is a viable channel | Verify listing rules and measure actual demo-to-install interest once authorized | Do not build distribution-specific code until requirements exist |

Do not count compliments, hackathon votes, a pricing survey, or synthetic case success as validated commercial demand. Major risks are onboarding friction, sparse evidence, stale contracts, overlapping incumbent features, and the cost of supporting diverse customer formats. Defensibility would have to come from trusted adapters, useful investigation workflows, domain expertise and adoption; none exists yet.

## Pitch narrative

“An order failed. The logs show an error, but support still has to work out which request violated which expectation. FlowTrace puts the transaction, the contract, and the relevant evidence in one case. It shows that the payment request lacks a required currency, explains what that proves and what it does not, and helps the engineer verify a correction in a local test. Use the same investigation in a visual workspace or your AI client.”

Demonstrate first; qualify scope immediately: three synthetic services, imported evidence, supported JSON/OpenAPI constraints, local verification. The next commercial milestone is a user independently solving a real sanitized case, not more speculative features.
