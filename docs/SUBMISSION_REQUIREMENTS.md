# Submission Requirements and Evidence Checklist

## T09 verification update — November 21, 2026

The actual [Dojo AI Hackathon page](https://www.trydojo.io/hackathons/dojo-ai-hack),
identified in the official [sitemap](https://www.trydojo.io/sitemap-hackathons.xml),
now provides public HTML and Event JSON-LD corroborating the exact user deadline:
**November 22, 2026 at 23:59 America/Costa_Rica**, or `2026-11-23T05:59:00Z`.
Start is November 20 at 09:00 Costa Rica. The earlier November 23 card display
is explained by the UTC end date; no backdating or deadline extension is implied.
The public page also lists registration closing November 20 at 23:59 CST,
teams of 1–4 and automatic Marketplace publication on project delivery.

Public frontend code and localization were inspected through read-only GETs.
They expose a 500-character description field, repository/video/deck/live-app
fields, conditional Marketplace category/tagline, and event-customizable
questions. Default save validation requires name, description, logo and banner
when the relevant built-ins are enabled; track selection is conditional on the
event configuration. **The authenticated event-specific form was not observed**:
browser access was unavailable and the native fallback stopped on a URL-policy
confidence error. No registration, save, upload, publication or submission was
performed. The owner must confirm existing registration/captain access, actual
track and required custom fields. A public code schema is not proof of the
active form's complete requirements.

See [T09 submission draft](T09_SUBMISSION_DRAFT.md) for exact observed built-in
labels and their confidence limits, proposed English values, media hosting plan,
remaining approvals and risk-ordered checklist. The final video is 2:44; it fits
the deployed default form's 2–3 minute video help text. That text does not verify
the active event's requiredness, eligibility or detailed judging rules.
No software license is selected, no hosted video/deck URL exists, and public
application publication remains unapproved. Final licensing/media findings are
owned by the T09 license review.

## Historical T00.5 ledger — November 16, 2026

Reviewed 2026-11-16. This is a requirements ledger, not confirmation of registration, eligibility, publication or submission. Owner for unresolved items: project owner, using the organizer's actual event page/rules or written response before the event.

## Source confidence

The project brief supplies the exact start/deadline and the rule that only event-period progress is evaluated. Existing planning documents explicitly label detailed organizer rules unconfirmed. Current [Dojo public publicity](https://www.trydojo.io/) describes a November 20–22 hackathon, Sunday delivery, separate hackathon/meetup registrations and automatic project publication on delivery. This is public event information, not a complete rulebook. The indexed event card also displays an end date of November 23 without a timezone; do not resolve that discrepancy by guessing. Preserve the user's November 22, 23:59 Costa Rica target until the organizer confirms the precise deadline.

No complete official rules document or authenticated submission form was retrieved in T00.5. Dates advertised publicly are corroborated; exact cutoff, eligibility and required fields remain unresolved where listed below. Do not invent a requirement because it is a sensible internal release practice.

| Item | What is known | Status / action before submission |
|---|---|---|
| Event dates | Publicity advertises November 20–22 and Sunday delivery | Publicly corroborated; retain source and confirm event timezone |
| Start | User instructs Nov 20, 09:00 Costa Rica / 15:00Z | User-provided; exact official start not independently verified |
| Deadline | User instructs Nov 22, 23:59 Costa Rica / Nov 23, 05:59Z | User-provided; reconcile timezone/end-card display with organizer |
| Pre-existing work | User states it is allowed, with event-period progress evaluated | Detailed organizer policy unverified; disclose all prior work regardless |
| Repository link | User wants a public T00 repository; no confirmed organizer GitHub requirement found | Internal target, not verified submission requirement; confirm URL/visibility/history/license expectations |
| Live demo | Local five-minute demonstration/video planned by this project | No verified requirement for hosted URL, live presentation or video duration; do not deploy by assumption |
| Marketplace packaging | Intended distribution channel | Seller eligibility, MCP packaging, artifact format, fees and review flow unresolved; no listing exists |
| Submission visibility | Public description says delivery publishes the project automatically | Treat submission as an external publication action requiring explicit user approval; verify exact visibility and content |
| AI coding tools | Public event invites AI coding tools; this project uses Codex for planning/audit and has separately disclosed pre-event AI-assisted development | Required disclosure format/model reporting is unresolved; maintain accurate internal record |
| Team/members | Solo-builder plan | Registration, allowed team size, member account/identity, age/location rules and teammate fields unresolved; do not invent members |
| Meetup | Publicity says meetup and hackathon registration are separate | Do not assume meetup attendance or registration satisfies hackathon registration |
| Judging/assets | No complete judging or asset/license rules retrieved | Confirm criteria, novelty/reuse limits, third-party assets and required evidence |
| Legal/license | No license selected in this repository | Do not call it licensed open source or add a license automatically; confirm organizer conditions before approval |

## AI assistance disclosure draft

“Codex was used before the event to prepare product/architecture documents, review repository history and create an execution kit. A separate T01 prototype and later pending corrections were developed before November 20 and remain disclosed as pre-event work. During the event, record the actual tools/models, task prompts, generated/edited components, human review and tests performed. The task queue recommends GPT-6 Astra, but a recommendation is not proof that a particular run used that model. No application code was added by T00.5.”

Complete the event portion with actual activity only. Do not publish full private chat logs, secrets or customer data as proof of AI use.

## Pre-event work disclosure draft

“Main's initial public candidate contains planning and release-preparation documentation. Separately, T01 was developed locally on November 16, with pending corrections preserved in a local backup. Those changes predate the competition and are not claimed as event implementation. Keeping them outside main does not erase prior work. The event baseline and subsequent revision range will identify actual changes made during the event, with any reuse explicitly disclosed.”

Do not attach the private backup bundle or raw T01 source to this disclosure. Original SHAs/dates and a high-level description can establish attribution without publishing implementation.

## Final checklist — all pending unless supported by an actual record

- [ ] Retrieve complete official rules and record source URL/date/version.
- [ ] Confirm exact deadline/timezone and pre-existing-work treatment.
- [ ] Confirm registration and actual team/member fields.
- [ ] Confirm repository, demo, video and Marketplace requirements.
- [ ] Resolve license/visibility decisions and historical publication findings.
- [ ] Review the final package, credentials scan, AI disclosure and event delta.
- [ ] Obtain explicit approval for the concrete public destination and submission content, including automatic publication behavior.
- [ ] Submit through the actual supported flow; record receipt, timestamp and accessible links.

Internal target: finish packaging by Sunday 20:00 Costa Rica and preserve the deadline buffer. This target does not establish an organizer cutoff. There is no submission receipt yet.
