# Third-party notices and distribution scope

This notice identifies third-party material and dependencies. It does **not**
license FlowTrace's original code, documentation or presentation content. No
public software license has been selected for this project. See the
distribution decisions below before distribution.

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

The current MP4 uses Microsoft Zira Desktop through local System.Speech. It is
synthetic speech. Public redistribution rights for that desktop voice output
remain unconfirmed in this audit; this notice grants no such rights. Clear the
rights or replace narration before public hosting. Existing raw browser
recordings and the pitch PDF provide an offline visual fallback.

## Distribution decisions still pending

The original T09 review (November 21, 2026) remains byte-for-byte in
[the historical archive](docs/archive/pre-t09.1.jsonl), record
`docs/T09_LICENSE_REVIEW.md`. T09.1 preserves its unresolved status and does not
supply new rights, select a project license or change any dependency.

| Decision | Current boundary |
|---|---|
| FlowTrace license | Owner must choose any software/content license and confirm organizer compatibility; none is added by cleanup. |
| Remotion eligibility | Confirm entity/headcount eligibility under the actual pinned 4.0.545 terms or the required Company License. |
| Zira narration | No authoritative grant for public distribution of this exact desktop voice output has been established; clear or replace it before hosting the MP4. |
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
future replacement, not work performed here. Full human listening remains NOT RUN.
