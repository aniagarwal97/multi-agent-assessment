# PDF design revision: Jenosize website reference

Current-path note: the later [layout revision](LAYOUT_REVISION.md) supersedes this checkpoint's directory layout, package count and artifact hash where applicable.

Date: 2026-11-30 (Asia/Bangkok). User requested a modern redesign inspired by
https://www.jenosize.com/th because the original PDF felt too AI-generated.
This supersedes the visual treatment and PDF hash in the Phase 5/6 checkpoints;
their implementation and clean-copy test evidence remains historical evidence.

## Current revision: footer and date removal (2026-12-01)

User requested removal of the footer basis tag and the date. Removed all rendered
source-reference footer text and the header date on every page; retained the
candidate-assignment label and page numbers. Source mappings remain in project
documentation and editable content for traceability. Body content/layout and
eight-page count remain unchanged. Rebuilt and rendered all eight pages, visually
reviewed each, and checked extracted text for removed date/basis text and retained
page numbers. No observed layout defects.

Current reviewed PDF: 37,086 bytes; SHA-256:

```text
fcf821a1af86d344f2221a793992c8d4564c50b20663bc8a3e493d2883346937
```

This is the current visual checkpoint; the original design hash below is
historical. Build receipt and submission ZIP/checksum were refreshed.

Subsequent packaging note (2026-12-01): optional Docker support adds three files
to the ZIP, making the current payload 36 files. See `DOCKER_EVIDENCE.md`.
The PDF, theme and reviewed PDF hash below remain unchanged.

## Reference inspection

Visually inspected the homepage hero and first content section in a browser,
and inspected computed typography/colors on that rendered page. Observed:

- Midnight-blue hero, bright cyan accents, blue/cyan/mint highlights, and a thin
  rising curve; pale background elsewhere in the site's design system.
- Inter typography, including a regular-weight hero heading rather than heavy
  bold headlines. The site's Thai text also uses IBM Plex Sans Thai; this English
  submission does not need Thai glyphs.
- Computed colors included `#000A1E`, `#00D2FF`, and `#F5FAFA`.

The PDF adapts those cues as an independently authored candidate submission.
No website copy, photography, logo image, or client case-study material was
reproduced. JENOSIZE is typeset as a text label, not presented as an official
logo or an endorsement.

## Changes and retained scope

- Midnight-blue cover and technical page; pale interiors for dense reading.
- Embedded Inter Regular/SemiBold, larger regular-weight titles, restrained
  cyan/blue accents, hairline table rules, and open marginal notes.
- Cover metric strip replaces the baseline table; all supplied baseline facts
  remain in the cover paragraph. Scope, exclusions, recommendation and weekly
  sequence are retained.
- Direct section headings replace slogan-style titles. Programmatic comparison
  against the prior packaged JSON confirmed all non-heading blocks on pages
  2-8 were unchanged. The client message, metrics, costs, staffing, test claims,
  and limitations were not altered.
- The CLI, fixtures, and automated behavior checks were not changed.
- Page count remains eight A4 pages. Existing Makefile build/render commands
  remain the entry points; no extra runtime font conversion is required.

## Font provenance and reproducibility

Inter is Copyright 2020 The Inter Project Authors, under SIL Open Font License
1.1. The license is included at `docs/submission/assets/fonts/OFL-Inter.txt`. Source font and
license were obtained from the Google Fonts repository:

- https://github.com/google/fonts/tree/main/ofl/inter
- https://github.com/rsms/inter

Included static files: `Inter-Regular.ttf` and `Inter-SemiBold.ttf`, instantiated
from the variable font at weight 400/600 and optical size 14 using FontTools.
FontTools was used for asset preparation only; PDF builds use the included TTFs
directly and need only the existing optional ReportLab/pypdf dependencies.
Font hashes now participate in PDF freshness verification and the ZIP manifest.

## Verification checkpoint

Ran `make pdf` and `make render-pdf` successfully. Inspected all eight rendered
pages at 1600px long edge: no observed clipping, overlaps, missing glyphs, or
unreadable diagram/table labels. Tables, source notes, page numbers, light/dark
contrast, cover typography and evidence-flow branches were reviewed.

Reviewed PDF: `dist/pdf/jenosize-candidate-submission.pdf`, 37,969 bytes.
SHA-256:

```text
b8aa27ad695e7fab517ff6f94d5c049f5f673103978cb032e2c717e0d2f36f3d
```

Packaging includes 33 explicit payload files plus `MANIFEST.json`: the previous
29 plus these two fonts, their license, and this revision record. `make package`
reruns automated checks and validates ZIP CRC, member hashes/sizes, safe paths,
and workspace identity. `make check-package` can repeat archive verification.
The external ZIP checksum and `build/reports/final-verification.json` identify the
current archive; PDF receipt identifies its current build sources.

All review remains assistant-performed. Candidate personal verification, actual
focused elapsed time, and real production performance remain unverified as
disclosed in the submission.
