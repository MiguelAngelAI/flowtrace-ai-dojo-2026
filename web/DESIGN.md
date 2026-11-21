# Workspace design

The local analyst investigates one immutable case revision. The [PRD](../docs/PRD.md) and [T05 specification](../docs/prompts/T05_VISUAL_WORKSPACE.md) own product scope.

- Dark ground `#0c121b`, panel `#131d2a`, raised controls `#1c2a3b`, restrained borders `#41526a`.
- Text `#e7eef7`, secondary `#adbbcd`, selection blue `#a6ccff`, unknown/partial amber `#f0c882`, observed failure coral `#ffb0aa`. Labels accompany color; styling supplies no diagnosis.
- System Segoe UI/sans at 15px and 1.55 line height; 26/19/16/14px headings. Consolas/Cascadia Code for identifiers and excerpts. No external fonts.
- Case identity and import precede a transaction/operation rail. The observed graph leads; findings sit beside Understand It. Exact evidence opens below with focus and scroll. Escape returns focus to the invoking control.
- Native controls, visible focus, disclosures for technical detail, solid confirmed/dashed inferred links and an equivalent event/relationship list. No decorative metrics or animation.
- Small screens stack the workflow. Graph fit recalculates on resize; dense text may require zoom, with the event list as a readable alternative.

Real desktop and mobile screenshots were reviewed. The focused refinement corrected graph clipping, inspector focus, control sizes and skip-link clipping. Selected text/control contrast pairs measured 6.60:1–14.53:1; the graph edge measured 7.44:1. One D01 axe WCAG 2 A/AA and 2.1 AA scan found zero violations. Keyboard journeys passed. This is not full accessibility certification; manual screen-reader testing was NOT RUN.

Guidance used: Impeccable, ui-ux-pro-max, accessibility-review and React performance guidance. build-dashboard was inspected for task structure; its metrics/publishing workflow did not fit. stop-slop informed copy restraint, not visual auditing. No remote design service or additional product scope was introduced. See [executed verification](../docs/T05_WORKSPACE.md).
