# Repository layout revision

Date: 2026-12-01 (Asia/Bangkok). User requested a conventional folder structure
suitable for Git. This supersedes earlier paths, package counts and PDF hashes;
source-path references in documentation were updated during migration.

## Layout and scope

- Application: `src/pilot/`; installable through root `pyproject.toml` with no
  third-party runtime dependencies and an optional `pdf` extra.
- Runnable inputs: `examples/knowledge_base.json` and `examples/tickets/`.
- Plans, decisions and arithmetic inputs: `docs/planning/`.
- Editable PDF and licensed font assets: `docs/submission/`.
- Historical/current verification: `docs/evidence/`; documentation index at
  `docs/README.md`.
- Developer/delivery tools: `scripts/`; behavior checks remain in `tests/`.
- Generated PDF/ZIP: `dist/`; previews, reports and temporary material: `build/`.
  Both directories, virtual environments, caches and local secrets are ignored.

Updated imports/setup, CLI defaults, Docker context/import path, Make commands,
PDF source paths, requirement mappings and ZIP payload selection. No business
logic or policy rules changed. Old setup's no-download claim is historical:
editable package installation can download the build backend. Runtime remains
standard-library-only. Docker directly uses `/app/src`, avoiding package install.

No license was selected for the user's application code, remote configured,
commit made, or repository published. Font licensing remains bundled.

## Verification

Assistant-performed checks on 2026-12-01:

- `make setup`: editable package installation succeeded. `make demo` and the
  installed `mali-pilot` entry point produced the expected outcomes.
- Fresh temporary source checkout, with no `.venv`, `build/` or `dist/` copied:
  `make setup`, `make demo`, `make test`, `make setup-pdf`, `make pdf`, and
  `make verify` all exited 0. This tests the path a source-only Git clone follows.
- Native behavior checks: two unittest methods / ten scenarios passed on Python
  3.14.0. Other declared Python versions were not executed.
- `make docker-demo docker-test`: rebuilt the moved source and passed all three
  demos plus the same two checks/ten scenarios on linux/arm64, Python 3.14.10.
  Current local image ID:
  `sha256:f131139e04a1790adb6c9b77e6a6850ad2183d4a7bcd32f4a4917abdaa91e2d0`.
- `make check-docs`: all requirement/decision/assumption IDs, seven phase
  checkpoints and relative Markdown links passed. Removed the old Makefile
  tracking one-liner in favor of `scripts/check_docs.py`.
- Git ignore audit in a temporary repository: `.venv`, build/dist, bytecode,
  egg-info, local secrets and OS files ignored; sampled source/configuration,
  examples, plans and font assets remain eligible for Git. The task workspace
  itself was not initialized, committed or pushed.
- Rebuilt the PDF with current source paths; still eight A4 pages, without header
  date or source-reference footers. Inspected all eight rendered pages; no
  observed clipping, overlap or unreadable labels. Only path references changed.
- Submission payload contains **39 files plus MANIFEST.json**. `make package`
  runs current checks and validates archive CRC, safe/unique paths, member
  sizes/hashes and byte identity with the workspace. The external ZIP checksum
  and `build/reports/final-verification.json` identify the final build.

Current reviewed PDF: `dist/pdf/jenosize-candidate-submission.pdf`, 37,104 bytes.
SHA-256:

```text
cb5b2a04cd4581c08dd56ffd86c11cf9f4f57eddd8bc82ad375ed69b92f1084a
```

Current outputs are generated and ignored by Git, not required source inputs.
To reproduce from a source checkout, run setup, setup-pdf, pdf, then package;
use render-pdf for visual review. No model/service deployment or new application
feature was introduced. Candidate personal review and actual focused duration
remain unverified as disclosed in earlier records.
