# Third-party notices and distribution scope

This notice identifies third-party material and dependencies. It does **not**
license FlowTrace AI's original code, documentation or presentation content.
The owner's intended strategy is proprietary distribution, preserving future
commercialization. No open-source license or new public reuse grant is added.
See the distribution decisions below before publication.

## Source material included in this repository

`presentation/t08/video/src/basic-captions.element.tsx` is adapted from Remotion's
[Basic Captions element](https://www.remotion.dev/elements/captions/basic-captions/),
created by Jonny Burger. The upstream page provides the
[source and manual installation instructions](https://www.remotion.dev/elements/captions/basic-captions.md).
The local copy condenses formatting and remains a separately identified
third-party component. It is used only by the video production project.

Remotion copyright and its exact installed 4.0.545 license text are retained in
[REMOTION_LICENSE.md](presentation/t08/video/REMOTION_LICENSE.md). The source
element is not relabeled as original FlowTrace work or relicensed under a
project-wide license. The independent `@remotion/captions` dependency declares
MIT in its package metadata; that does not convert the Remotion engine or this
upstream element into an all-MIT project. Confirm applicable Remotion eligibility
and distribution terms before publishing the presentation source or video.

## Dependencies installed separately

The application uses third-party software including FastAPI, Starlette,
Pydantic, JSON Schema/OpenAPI validators, HTTPX2, the official Python MCP SDK,
Next.js, React, React Flow, Tailwind CSS and testing/build tools. Their exact
versions are pinned in `requirements-win-py312.lock`, `web/package-lock.json`
and the isolated `presentation/t08/video/package-lock.json`.

The [machine-readable inventory](docs/evidence/T09_LICENSES.json) records the
actual installed metadata and hashes of discovered license/notice files.
Dependency licenses remain those of their respective owners; this notice does
not replace the upstream licenses. Preserve installed license/copyright/NOTICE
files whenever distributing a dependency or compiled bundle containing it.

`caniuse-lite` browser-support data (Ben Briggs and contributors, derived from
Can I Use) is declared CC BY 4.0. The unmodified pinned data is installed from
[the upstream project](https://github.com/browserslist/caniuse-lite), under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It is a build
dependency, not a FlowTrace benchmark or product claim.

The source-only package intentionally excludes `node_modules`, virtual
environments, wheels, `.next`, browsers, FFmpeg executables/DLLs and font files.
An installer, Docker image or Marketplace binary package would require a fresh
distribution audit, including MPL/LGPL/GPL source/notice obligations.

## Presentation assets

Screenshots and graphs are captures of the event implementation with synthetic
data. The icon paths in `web/components/icon.tsx` are repository-authored SVG
geometry; no external icon pack is imported. No stock photography, music or
customer data was used. System fonts are referenced by name; font files are not
included. PowerPoint/PDF embedding and media permissions are reviewed below.

The original T08 MP4 uses Microsoft Zira Desktop through local System.Speech. It is
synthetic speech. Public redistribution rights for that desktop voice output
remain unconfirmed in this audit; this notice grants no such rights. Clear the
rights before hosting that original. T09.2 preserves it locally and replaces
the release narration with ElevenLabs. The separate silent, subtitled fallback
also remains available; removing speech does not settle other media rights.

## Distribution decisions still pending

The original T09 review (November 21, 2026) remains byte-for-byte in
[the historical archive](docs/archive/pre-t09.1.jsonl), record
`docs/T09_LICENSE_REVIEW.md`. The November 22 T09.2 review below updates current
distribution intent and provider discovery without altering that historical review.

| Decision | Current boundary |
|---|---|
| FlowTrace AI original code | Proprietary strategy requested; approve any specific evaluation/distribution grant after reviewing organizer requirements. No OSS license added. |
| Remotion eligibility | Owner reports being the sole developer; individual use fits the retained 4.0.545 license. A different distributing entity would require its own eligibility check. |
| Legacy Zira narration | Excluded from the current reviewer package. Public redistribution rights remain unverified; establish them before reusing the original T08 voice output. |
| ElevenLabs replacement | Active Starter tier verified through official OAuth MCP at T09.2 generation. The final video uses nine original River takes and the T09.3 replacement closing. Publication approval remains separate. |
| Windows/Office | Confirm installed entitlements cover intended use; successful export/activation is not an entitlement audit. |
| Marketplace | Confirm actual delivery type, organizer/seller terms and the rights needed for submission/public listing. |

The reviewed inventory contains 48 Python distributions, 152 frontend lock
locations (101 installed) and 298 video lock locations (249 installed; 17 custom
Remotion terms). These are locations, not unique packages. Python metadata includes
MIT/BSD/Apache/PSF-family terms. Frontend dependencies include MPL-2.0
axe/lightningcss, LGPL-3.0-or-later sharp/libvips bundles and CC BY caniuse-lite;
video helpers include MPL Mediabunny. Installed metadata and discovered license
hashes are evidence, not certification of every embedded/native dependency.
`httpx2==2.16.2` is the pinned Pydantic-maintained distribution, not a spelling error.

For any future binary/container/installer release, retain upstream copyright,
license and NOTICE material and review relevant source-availability/relinking
obligations. The current package contains no dependency/runtime binaries or
standalone font files. The accepted PPTX has no embedded font parts; the PDF has
four font-file references from PowerPoint export. Editable fonts can substitute
on other machines. No Windows/Office entitlement or trademark/patent clearance is
claimed by these observations.

The local rendering FFmpeg reports n7.1 GPL v2 or later. Its executable/DLLs are
excluded; generated media does not establish clearance for its voice/fonts/content.
The exact Remotion license file remains unchanged. Consult the applicable
[v4 terms](https://www.remotion.dev/docs/terms-4-0),
[eligibility guidance](https://www.remotion.dev/docs/license/faq),
[Microsoft font FAQ](https://learn.microsoft.com/en-us/typography/fonts/font-faq),
[product license portal](https://www.microsoft.com/en-us/useterms) and
[FFmpeg guidance](https://ffmpeg.org/legal.html). The v4 terms and Microsoft portal
were reachable at T09.1's read-only review; no owner-specific entitlement was verified.
Azure Speech output terms concern a different service and do not settle Zira
Desktop rights. A human recording or separately cleared provider is a possible
replacement. Full human listening remains NOT RUN.

## Practical publication policy

Keep the local reviewer source package separate from any future installer,
container or hosted service. Dependency licenses do not license the original
application: the installed official MCP SDK 2.3.0 and React Flow 12.12.1 are MIT,
with their copyright/permission notices still required for redistributed copies.
Remotion 4.0.545 has its own retained license: eligible individuals, qualifying
nonprofits and for-profit organizations with up to three employees may create
commercial videos; other organizations need its Company License. The owner states
that he is the sole developer. Individual eligibility relies on that statement,
not a corporate entitlement audit. Windows/Office entitlements remain unverified.

Public source is not private source. [GitHub's terms](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#5-license-grant-to-other-users)
permit viewing and forking through the service even without an OSS license.
[Dojo's general terms](https://www.trydojo.io/terms-of-service#user-content)
retain content ownership but require a worldwide, non-exclusive, royalty-free
grant to use, display and distribute submitted content in operating the service.
The public terms reviewed November 22 do not state a mandatory OSS license.
They do not settle the authenticated event form or Marketplace seller/end-user
requirements. Approve those actual grants and delivery requirements before
submitting; this review accepts no agreement on the owner's behalf.

## ElevenLabs narration clearance

The release workflow used the official
[hosted MCP](https://elevenlabs.io/docs/eleven-agents/operate/hosted-mcp) with OAuth
for account verification, stock voices, speech generation and word-timed
transcription. No API key was copied into source, command arguments or Git.

[ElevenLabs terms](https://elevenlabs.io/terms-of-use) distinguish free
non-commercial use from paid subscription commercial use, subject to other policies
and voice-specific rights. On November 22, the account reported active **Starter**
before and after the T09.2 generation. The selected premade voice was **River**
(`SAz9YHcvj6GT2YYXdXww`), using `eleven_multilingual_v2`; no voice was cloned.
The T09.2 run generated ten takes and used Scribe v1 transcription, consuming
2,631 of 40,000 included credits with no reported overage. The
[T09.2 verification](docs/evidence/T09_2_VERIFICATION.json) retains the paid-tier
and usage evidence. T09.3 generated one replacement closing take with the same
voice and model, recording 154 additional credits; no separate account-tier
check is recorded for that replacement. The final video uses nine original
takes plus that replacement; its
[T09.3 media record](docs/evidence/T09_3_MEDIA.json) preserves the generation and
verification details. The observed paid tier meets the reviewed commercial-use
condition; it is not blanket clearance for unrelated content or platform terms.

The release evidence records provider/model/voice/date, usage and audio hashes.
Private account identifiers, temporary download URLs, OAuth credentials and raw
provider responses stay out of Git and the reviewer ZIP. The T09.2 verification
retains the initial connection and unused provider-draft history. Current media
verification and publication boundaries are in
[the release record](docs/HACKATHON.md#t093--public-video-polish).
