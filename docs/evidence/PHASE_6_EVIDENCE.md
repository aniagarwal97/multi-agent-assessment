# Phase 6: final reproduction and delivery evidence

Date: 2026-11-30 (Asia/Bangkok). Verification performed by the coding assistant.
Candidate personal execution/review remains pending and is not claimed.

Revision note: the later website-inspired design revision supersedes this
checkpoint's PDF hash and 29-file package count. See `DESIGN_REVISION.md` for
the current eight-page PDF and 33-file payload. Original clean-copy evidence
below remains valid for the unchanged CLI/tests; final archive checks are rerun.

## Clean-copy reproduction: passed

Copied only the submission payload into a fresh temporary directory outside
the workspace, with no existing `.venv`. Removed Python path/environment
overrides for the command sequence. Created a new virtual environment using
Python 3.14.0. Before optional PDF setup, `pip list --format=json` contained only
pip: the CLI and tests ran without third-party packages.

| Command | Observed exit | Result |
| --- | ---: | --- |
| `make setup` | 0 | Fresh environment created, no package downloads |
| `make run` | 0 | Default delivery draft with approved source |
| `make demo` | 0 | Delivery/returns drafts and unsupported-ticket manual fallback |
| `make test` | 0 | Two unittest checks; ten scenario subtests passed |
| `make check-estimates` | 0 | Capacity boundaries and fictional budget arithmetic passed |
| `make check-docs` | 0 | Tracking IDs/phase structure present |
| `make setup-pdf` | 0 | Optional authoring dependencies installed in fresh environment |
| `make pdf` | 0 | Eight A4 pages rebuilt from the copied sources |
| `.venv/bin/python scripts/delivery.py verify` | 0 | PDF/source hashes and section/page checks passed at clean-copy checkpoint |

This tested the documented CLI and PDF reproduction on Python 3.14.0/macOS,
not every Python 3.10+ version or operating system. The final coverage/archive
checks and refreshed PDF-status wording were added after that clean-copy
checkpoint. Final archive member identity ensures the delivered application,
fixtures and tests are the same versions that passed clean reproduction.

## Requirement and provenance review

`REQUIREMENT_COVERAGE.json` maps R01-R16 to concrete files and PDF pages.
Semantic review checked discovery/scope, metric denominators/clock/comparison,
effort/cost arithmetic, decision rules, data flow, actual tests, operational
plans, ownership/coaching/absence, auto-send response, and reusable handover.

Cost/capacity review matched the machine-readable assumptions: 604 contributor
hours in four weeks, 618 including follow-up, plus 26 manager hours =644 total;
base operating envelope THB 11,000 and THB 14,000 headroom. Rates and traffic
remain invented assumptions, with provider quotes and client agreement pending.
The two primary criteria and seven-day-after-resolution follow-up match across
the pilot plan, operating plan, client update, and PDF.

The KB/policies, approval names, ticket IDs/questions, and scenario company were
created for this assignment. Reviewed included data and source files; found no
real customer records, credentials, or proprietary code. No original assignment
PDF, environments, caches, raw terminal logs, temporary paths, or rendered-page
images are delivery payloads. Automated fictional labels alone are not proof of
provenance; this record also describes the assistant's content review.

## Final PDF and archive checkpoint

`make verify` passed (exit 0): tracking, estimates, two behavior checks/ten
scenarios, eight A4 pages, section/title flow, PDF build/source hashes, and
R01-R16 artifact/page links. Rendered all eight current PDF pages using
`make render-pdf` and visually inspected every image. No observed clipping,
overlaps, missing glyphs, or unreadable diagram/table content. PDF pages 5 and 8
now accurately describe assistant clean-copy checks and personal-review status.

Final PDF: `dist/pdf/jenosize-candidate-submission.pdf`, 66,135 bytes.
SHA-256 of the reviewed artifact:

```text
992d3aafc3206d4fee1e6337e1bdd71f5e0c10ab5c625b91ecb97a713ed1bd65
```

The initial archive build passed with **29 payload files plus MANIFEST.json**.
CRC validation, unique/safe member paths, each member's SHA-256/size, and
byte-for-byte identity with the workspace passed. The archive is regenerated
after finalizing this record; `make package` performs verification and these
integrity checks for that final build as well. `make check-package` can rerun
the archive/workspace comparison independently.

Delivery paths:

- `dist/jenosize-submission.zip`: all 29 explicit payload artifacts and manifest.
- `dist/jenosize-submission.zip.sha256`: checksum of the completed ZIP.
- `dist/pdf/jenosize-candidate-submission.pdf`: standalone eight-page document.
- `dist/pdf/jenosize-candidate-submission.build.json`: PDF hash and build-source
  hashes; prevents silently packaging a PDF made from outdated content.

The ZIP hash is intentionally external to its own payload to avoid circular
hashes. PDF rebuilds can change metadata; rerender/review changed content and
repackage, then use the newly generated checksum. No external submission,
publication, or client message was performed.

## Honest remaining limitations

- Candidate personal verification has not been reported. Assistant-performed
  implementation, checks, and visual review are explicitly attributed.
- The mock is an exact allowlist/template experiment, not a production model or
  integration. Live performance, business outcomes, authenticated approval,
  enforced review/send controls, privacy processing, and recovery objectives
  remain future evaluation or implementation work.
- The client update has not been sent; release checklist is an unexecuted template.
- Actual focused time across all phases was not independently tracked. The six
  hours is a planned budget, not a verified completion duration.
- There is no optional recorded video demo. `make demo` reproduces the required
  working slice; a video is optional in the brief.
