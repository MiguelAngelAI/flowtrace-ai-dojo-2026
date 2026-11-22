# Third-party notices and distribution scope

This notice identifies third-party material and dependencies. It does **not**
license FlowTrace's original code, documentation or presentation content. No
public software license has been selected for this project. See the
[T09 license review](docs/T09_LICENSE_REVIEW.md) before distribution.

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
included. PowerPoint/PDF embedding and media permissions are described in the
license review.

The current MP4 uses Microsoft Zira Desktop through local System.Speech. It is
synthetic speech. Public redistribution rights for that desktop voice output
remain unconfirmed in this audit; this notice grants no such rights. Clear the
rights or replace narration before public hosting. Existing raw browser
recordings and the pitch PDF provide an offline visual fallback.
