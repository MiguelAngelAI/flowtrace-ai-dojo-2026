# T09 license and third-party asset review

Reviewed 2026-11-21, America/Costa_Rica, against event revision
`cb9c28a64824b330e2a2e1abd60f39e67145221e` and the actual T08 media.
This is a scoped distribution review, not a legal opinion or permission to
publish. **Status: PARTIAL for public/Marketplace clearance.** No project
license was added, dependency changed or external publication performed.

## Decisions still required

1. **FlowTrace license:** the owner has not selected a software/content license.
   Public GitHub visibility alone does not grant general reuse rights. Select
   suitable terms only with explicit owner approval and check organizer rules.
2. **Remotion eligibility:** confirm that this work is owned/operated by an
   individual or other entity eligible under the pinned version's Free License,
   or establish the appropriate Company License. A solo-builder plan is not
   proof of the owner's legal entity/headcount.
3. **Zira audio:** authoritative public redistribution/commercial-use permission
   for this exact local desktop voice output was not established. Before
   publishing the narrated MP4, confirm applicable Windows/voice rights or replace
   narration with the owner's recording or a separately cleared provider.
4. **Office/Windows entitlement:** confirm the operator's installed licenses
   cover the intended use. Product activation or successful export is not proof
   of commercial-use entitlement. No activation keys/account data were inspected.
5. **Marketplace package terms:** organizer/seller redistribution conditions and
   accepted delivery type remain external decisions. Do not describe this as a
   fully licensed open-source or paid installer release.

The muted original browser recordings, screenshots and pitch remain useful
visual fallback material; they do not resolve project licensing or organizer
conditions. No new audio account, paid plan or license was purchased.

## Actual dependency inventory

[T09_LICENSES.json](evidence/T09_LICENSES.json) records exact names, versions,
declared license metadata, lock identity and discovered local license-file
hashes. Counts are **lock locations**, not unique package names:

| Area | Reviewed | Important findings |
|---|---:|---|
| Python application/test lock | 48 distributions; all installed versions match | MIT/MIT-0, BSD, Apache-2.0 and PSF-family notices; every distribution has at least one discovered license file |
| Frontend lock | 152 package locations; 101 installed | Predominantly permissive; MPL-2.0 in axe/lightningcss, LGPL-3.0-or-later in sharp/libvips native bundles, CC BY 4.0 in caniuse-lite |
| Isolated video lock | 298 package locations; 249 installed | 17 lock locations declare custom Remotion terms; several auxiliary Remotion packages declare MIT; Mediabunny/encoders use MPL-2.0 |

Not-installed records are mostly optional platform variants. License metadata is
an inventory signal, not proof of every bundled native library's compliance.
Some installed npm packages have no top-level license file despite declaring a
license; that absence is recorded. Embedded/deep dependency notices are not
exhaustively certified. The native sharp README additionally lists libvips,
glib, pango and other libraries with distinct terms, including LGPL, MPL 1.1,
BSD-like and codec/patent notices. Do not reduce this to "all dependencies MIT."

The prior suspicious-looking `httpx2==2.16.2` is the actual Pydantic-maintained
distribution, with BSD-3-Clause metadata and an installed copyright/license
file naming Pydantic and Encode. Its name/version match the lock; T07 separately
verified registry/wheel/source hashes. The current
[official PyPI release](https://pypi.org/project/httpx2/2.16.2/) corroborates
that provenance. No replacement or spelling correction is warranted.

## Source package versus redistributed binaries

The recommended package contains project source, lockfiles, synthetic fixtures,
documentation and reviewed presentation assets. It does not contain virtual
environments, `node_modules`, `.next`, wheels, browsers, codec DLLs or font files.
Recipients install dependencies from their upstream distributions. This avoids
claiming that an audited source archive is already a compliant offline installer.

If dependencies or compiled frontend bundles are later redistributed:

- Preserve MIT/BSD/PSF notices and license texts. MIT requires its copyright and
  permission notice with covered copies. [MIT text](https://opensource.org/license/mit).
- Preserve Apache license and applicable NOTICE/attributions, and identify
  modifications to covered files. [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0).
- MPL-covered libraries need their license/source availability obligations
  satisfied; file-level copyleft does not automatically license all independent
  FlowTrace source under MPL. [Mozilla FAQ](https://www.mozilla.org/en-US/MPL/2.0/FAQ/).
- LGPL native libraries require a distribution plan covering notices,
  corresponding source and the applicable replacement/relinking rights. The
  existing metadata alone does not complete that plan. The
  [GNU FAQ](https://www.gnu.org/licenses/gpl-faq.en.html#LGPLStaticVsDynamic)
  distinguishes private use from conveying library binaries.
- Preserve attribution/license/change information when redistributing the
  CC BY data. [Creative Commons terms](https://creativecommons.org/licenses/by/4.0/).

No dependency source was modified for T09. Full license texts remain in the
installed upstream distributions; the JSON inventory records their hashes.
[THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) identifies the copied source
component and dependency boundary without selecting a license for FlowTrace.

## Remotion and video source

The actual engine is **Remotion 4.0.545**, not an assumed MIT library. Its
installed `LICENSE.md` allows eligible individuals and small organizations to
make commercial or noncommercial videos, and restricts selling/relicensing a
derivative of Remotion itself. The exact text is preserved as
[REMOTION_LICENSE.md](../presentation/t08/video/REMOTION_LICENSE.md).
The official site currently links upcoming v5 terms; those must not silently
replace the [v4-specific terms](https://www.remotion.dev/docs/terms-4-0) for this
audit. Current [eligibility guidance](https://www.remotion.dev/docs/license/faq)
also depends on the entity/team, not just how many people touched this video.

The Basic Captions source is copied/adapted from the official element by Jonny
Burger, with condensed formatting. The upstream page explicitly provides
[manual source installation](https://www.remotion.dev/elements/captions/basic-captions.md).
Attribution and the upstream license are retained separately. This review does
not claim a separate unconditional MIT grant for the element merely because the
`@remotion/captions` utility package declares MIT.

The installed Windows FFmpeg binary reports **n7.1, GPL v2 or later** via an
actual `ffmpeg.exe -L` call (exit 0), with `--enable-gpl` and codec libraries.
It is a local render tool, not an application dependency or included executable.
Distributing the tool/bundled DLLs needs its own source/notice compliance; see
[FFmpeg's legal guidance](https://ffmpeg.org/legal.html). The
[GPL output guidance](https://www.gnu.org/licenses/gpl-faq.en.html#WhatCaseIsOutputGPL)
distinguishes generated media from software copies. This does not settle codec
patents or the separate rights in the voice, fonts and content.

## Fonts, icons and media

The UI/video specify Segoe UI, Consolas, Arial and system fallbacks by CSS name.
The deck uses Segoe UI/Consolas. There are **zero tracked font binaries**. The
accepted PPTX has **zero embedded font parts**; the PDF contains four font-file
references for Segoe UI variants and Consolas, exported by installed PowerPoint.
No font extraction or conversion was performed.

Microsoft permits Windows-font names in CSS stacks and describes raster graphic
and video text output as allowed subject to the application license. PowerPoint
document embedding follows font permissions; font-file web hosting/app bundling
is a separate right. The audit relies on Office's export behavior, not a claim
that every font entitlement was manually certified.
[Microsoft font FAQ](https://learn.microsoft.com/en-us/typography/fonts/font-faq).
Editable decks may substitute fonts on machines lacking these fonts.

The twelve icons are inline repository-authored SVG paths in
`web/components/icon.tsx`; no Lucide or other external icon package is installed
by the project. React Flow's visible attribution is retained in authentic UI
captures. All screenshots are of synthetic event-branch cases. No stock media,
music, customer logo, testimonial or production data was used. This is a source
and dependency inspection, not a trademark clearance for the temporary name.

## Synthetic narration

The MP4 uses **Microsoft Zira Desktop**, generated locally by System.Speech from
the authored English script. No Azure Speech account/service was used. The
general [Microsoft license portal](https://www.microsoft.com/en-us/useterms)
provides product/channel terms; this audit did not establish a specific grant
for external distribution of this desktop voice's generated audio.
The [Azure paid-tier TTS output terms](https://www.microsoft.com/licensing/terms/productoffering/microsoftazure/mosa)
refer to a different service and must not be applied retroactively to Zira.
Community Q&A and successful WAV generation are not sufficient rights evidence.

Keep the current narration local until the owner clears it or chooses a
replacement. A human recording of the existing script or an explicitly
licensed provider is a feasible future action; it has not been performed here.
Synthetic-speech disclosure is already present in the T08 materials but does
not itself grant redistribution rights.

## Verification and limits

Executed: Python installed-version/lock assertions for all 48 pins; npm
lock/installed metadata inventory; license-file hashing; native sharp notice
inspection; FFmpeg license output; PPTX ZIP font-part inspection; PDF font
reference inspection; tracked font-file check. Primary licensing pages were
accessed on November 21, 2026 Costa Rica time (November 22 UTC).

Failed retrievals of two GNU direct pages and an obsolete Windows terms URL
were not treated as permission; the current official license portal, indexed
GNU primary text and installed license texts supplied the available evidence.
No Marketplace redistribution certification, independent legal opinion,
Windows/Office entitlement audit, trademark/patent clearance or public license
approval is claimed. Resolve the five decisions above before the corresponding
publication step; none prevents retaining the reviewed local package.
