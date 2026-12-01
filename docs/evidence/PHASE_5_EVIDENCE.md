# Phase 5: eight-page submission draft

Recorded: 2026-11-30 (Asia/Bangkok). Built and inspected by the coding assistant.
Candidate personal verification and Phase 6 clean-environment/package checks
remain pending. This is a reviewable draft, not an externally submitted file.

## Artifacts and build

- PDF: `dist/pdf/jenosize-candidate-submission.pdf`
- Editable content: `docs/submission/content.json`; page 7 imports the body of
  `docs/planning/CLIENT_UPDATE.md` so the client response has one text source.
- Builder: `scripts/build_pdf.py` with a vector data-flow diagram and embedded
  Bitstream Vera regular/bold fonts bundled with ReportLab.
- Optional authoring dependencies: `pyproject.toml` (ReportLab 4.4.9,
  pypdf 6.21.4). The local CLI and behavior tests still need no dependencies.

Commands run successfully:

```sh
make setup-pdf
make pdf
make render-pdf
```

`make pdf` requires exactly eight content pages and verifies output page count,
A4 layout generation, and expected section/title text on each page. It fails on
unexpected page flow rather than silently accepting a ninth page. Visual QA is
separate: page count and extracted text do not establish good layout.

## Content coverage

| Page | Contents | Requirements |
| --- | --- | --- |
| 1 | Recommendation, scope, exclusions, four-week outline, assumptions | R02 |
| 2 | First-two-day discovery, two criteria, baseline and comparison plan | R01, R03 |
| 3 | Effort, cost assumptions, sensitivity, expand/hold/stop/pause | R04, R05 |
| 4 | Vector data-flow sketch, runnable outcomes and mock limitations | R06, R07 |
| 5 | Actual test results; proposed logging/privacy/rollback; agent disclosure | R08-R10 |
| 6 | Weekly capacity/owners, junior coaching, senior-absence coverage | R11, R12 |
| 7 | Fictional client response to auto-send request | R13 |
| 8 | Reusable checklist/adoption, run/build commands, honest draft status | R14; partial R15-R16 |

Client acceptance, runtime controls, vendor quotes, real pilot outcomes, and
candidate personal verification are explicitly not claimed. The document
distinguishes the six-hour assignment budget from estimated four-week pilot
effort and discloses that focused elapsed time was not independently tracked.

## Visual and structural review

Rendered all pages to `build/pdf-preview/submission-1.png` through `submission-8.png`
using Poppler. First render exposed a tight capacity-table header and a diagram
label crossing an arrow; both were corrected. Embedded fonts replaced system
font substitution. Reviewed all eight rebuilt page images at 1600px long edge:
no observed clipping, overlaps, broken glyphs, or illegible tables/diagram.
Headers, footers, page numbering, margins, and section flow were checked.

Structural inspection using pypdf confirmed eight A4 pages, extractable text,
expected section/title placement, and embedded regular/bold fonts. File size at
this checkpoint: 66,112 bytes.

SHA-256 of the visually reviewed PDF:

```text
965f581ae87a1f973693642258982eee8f9737522bbdd2af490919d8cabdb090
```

Rebuilding can change PDF metadata and therefore this hash. Any content or
layout edits require rerender/review; final package hashes belong to Phase 6.
