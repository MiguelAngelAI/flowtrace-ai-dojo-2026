# Workspace design

The local analyst investigates one immutable case revision. The [architecture](../docs/ARCHITECTURE.md) and [scenario gates](../docs/DEMO_SCENARIOS.md) own product scope. This refinement follows the user request for a polished product whose visible controls work.

## Visual language

Dark ground `#0b1018`, neutral panel `#121b27`, raised controls `#1b2839`, control border `#607a9c` and decorative divider `#293749`. Text `#e8eef7`, secondary `#a7b6ca`, selection blue `#a9caff`, partial/unknown amber `#f3cb86`, observed failure coral `#ffb8b0`. Text labels accompany color; styling supplies no diagnosis. System Segoe UI/sans at 14px and 1.6 line height; headings 26/17/15/13px. Consolas/Cascadia Code is reserved for identifiers, pointers and source content. No external fonts or new dependencies.

A compact header holds the brand and memory-only session. Collapsible case management keeps create/open/switch available while the current case and immutable revision remain prominent. Case ID copy has explicit success and a selectable keyboard fallback on clipboard denial. Token guidance remains visible and associated with its field.

The transaction/operation rail anchors the workspace. At wide widths, the observed flow and Understand It are visible beside each other, with findings beneath the flow. Narrower containers stack the same content. The selected finding's observation, expectation and contract pointers stay visible; the general transaction summary is expandable to avoid repeating the overview. All engine explanations remain available. The exact-source inspector docks on very wide screens and joins the document flow on smaller screens; selection, retry and pagination focus it, while Escape restores the invoking control.

React Flow keeps every supplied node and edge. Node position uses service columns, then timestamp/label/ID ordering purely for presentation; it adds no causal inference. Confirmed relationships use solid lines; inferred associations are dashed. Keyboard event and relationship lists remain equivalent alternatives. Dense mobile graphs can require zoom.

Controls use one stroke-icon vocabulary, visible focus and consistent hover/disabled/loading/error states. Disclosures show open/closed indicators. No nonfunctional navigation, decorative metrics, fabricated diagnostics or marketing claims were added.

## Verification boundaries

See the [refinement evidence](../docs/evidence/T05_UI_REFINEMENT.json) for executed checks and fresh Playwright captures. Existing T05 results remain in [the original verification manifest](../docs/evidence/T05_VERIFICATION.json). Automated axe and sampled contrast measurements supplement real keyboard tests; they do not certify complete accessibility. Manual screen-reader and additional browser engines remain NOT RUN. The zoom checks explicitly distinguish CSS magnification from a 640px reflow viewport; they do not claim a manually operated browser zoom test.

Guidance used: Impeccable Operate/polish/craft-floor, accessibility-review and existing React/browser testing guidance. The stack, security boundary and canonical task scope take precedence. No remote design service, hosted backend or T06 implementation was introduced.
