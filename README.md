# Mali Home AI service pilot

A small, fictional customer-service experiment: return an approved, sourced
policy draft for human review, or route the ticket to manual handling. It uses
an explicit question allowlist and deterministic templates, with no live model,
network calls, API keys, or third-party application dependencies.

## Quick start

Use Python 3.10+ and Make from the repository root:

```sh
make setup
make demo
make test
```

Setup creates `.venv` and installs the package in editable mode using
`pyproject.toml`. Pip may download the build backend; the application and tests
have no third-party runtime dependencies. To choose an interpreter, use
`make setup PYTHON=/path/to/python3`.

Run a single example:

```sh
make run
make run TICKET=examples/tickets/returns.json
make run TICKET=examples/tickets/unsupported.json
```

After setup, the equivalent direct commands are:

```sh
.venv/bin/python -m pilot --ticket examples/tickets/delivery.json
.venv/bin/mali-pilot --ticket examples/tickets/returns.json
```

Commands assume the repository root as the working directory. `KB=path/to/kb.json`
selects another fictional knowledge base for `make run`. Use `RUN_PYTHON=...`
only with an interpreter that has this package installed. For source-only use
without installation: `PYTHONPATH=src python3 -m pilot --ticket examples/tickets/delivery.json`.

## Project layout

```text
.
├── pyproject.toml             # Package metadata, CLI entry point, optional PDF deps
├── Makefile                  # Development and delivery commands
├── Dockerfile
├── src/
│   └── pilot/                # Application package
├── tests/                    # CLI-level behavior checks
├── examples/                 # Fictional KB and runnable ticket inputs
├── scripts/                  # PDF, estimates, documentation and ZIP tooling
├── docs/
│   ├── planning/             # Scope, decisions, pilot/operations plans, estimates
│   ├── submission/           # Editable PDF content and licensed font assets
│   └── evidence/             # Verification records and requirement mapping
├── build/                    # Generated previews, reports and temporary work (ignored)
└── dist/                     # Generated PDF, submission ZIP and checksums (ignored)
```

See the [documentation index](docs/README.md) or
[project record](docs/planning/PROJECT_RECORD.md) for requirements and decisions.

## Optional Docker execution

With Docker Desktop or Docker Engine running, no local Python setup is needed:

```sh
make docker-demo
make docker-test
```

Both targets first run `make docker-build`. The first build needs Docker Hub
access for the pinned multi-platform Python 3.14 slim image. Only source, tests
and fictional examples enter the image. Containers run as UID/GID 10001 with
no network, a read-only root filesystem and a temporary `/tmp` for tests. They
are removed after execution. No host mounts, ports, Compose, or PDF dependencies
are used. The container uses `/app/src` on its Python import path, without an
application install or package downloads.

To use Docker without Make:

```sh
docker build -t jenosize-pilot:local .
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges --tmpfs /tmp:rw,nosuid,nodev,noexec,size=16m jenosize-pilot:local
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges --tmpfs /tmp:rw,nosuid,nodev,noexec,size=16m jenosize-pilot:local python -m unittest discover -s tests -p 'test_*.py' -v
```

Override the default delivery command with `python -m pilot --ticket
examples/tickets/returns.json` for another built-in example. Set
`DOCKER_IMAGE=your-name:tag` consistently to change the local image name.
`TICKET`/`KB` variables apply to native execution, not the fixed Docker demo.
Refresh the pinned base digest deliberately when updating the runtime. Actual
platform/results are documented in [Docker evidence](docs/evidence/DOCKER_EVIDENCE.md)
and the latest [layout revision](docs/evidence/LAYOUT_REVISION.md).

## Input, output and checks

Tickets require nonempty `id`, `question` and `language` strings. Use fictional
inputs only. The CLI emits JSON:

- Approved matching policy: `draft_for_review`, suggested reply, source
  ID/version/excerpt, and `review_required=true`.
- Missing, unsupported, conflicting or unapproved evidence: `manual_handling`,
  a reason, null draft/source, and review required. Declared non-English inputs
  also route manually.
- Invalid JSON/schema or unreadable files: exit 2, JSON error on stderr, no draft.
  A valid manual route exits 0.

Matching ignores case, repeated spaces and trailing `.?!` punctuation only.
Unknown paraphrases normally fall outside the allowlist. The mock copies the
approved policy into a fixed reply template; it is not semantic retrieval or a
generative model. Approval flags and declared language are trusted fixture data.
There is no sending capability or review interface.

`make test` runs two CLI-level unittest checks with ten scenario subtests.
`make demo` prints all three examples; it does not assert correctness.

## PDF and submission package

Install optional authoring dependencies, build, and inspect the eight-page PDF:

```sh
make setup-pdf
make pdf
make render-pdf
make package
make check-package
```

`make setup-pdf` installs the `pdf` extra from `pyproject.toml` (ReportLab/pypdf).
`make render-pdf` additionally needs Poppler's `pdftoppm` on PATH; install Poppler
with your system package manager if absent. It writes PNGs to
`build/pdf-preview/` for manual inspection. Page count/text checks do not replace
visual review.

Edit `docs/submission/content.json`; the client-update body is imported from
`docs/planning/CLIENT_UPDATE.md`. Inter font assets and their SIL Open Font
License are bundled under `docs/submission/assets/fonts/`. The theme follows
Jenosize's midnight-blue/cyan visual direction. The date/source-reference
footers are intentionally omitted; page numbers remain.

Outputs:

- `dist/pdf/jenosize-candidate-submission.pdf`: eight A4 pages.
- `dist/jenosize-submission.zip`: code, examples, docs, editable submission source,
  fonts and generated PDF, with an integrity manifest.
- `dist/jenosize-submission.zip.sha256`: ZIP checksum.

`make verify` runs tests, documentation/estimate checks, PDF structure/freshness,
requirement links and fixture-label checks. Run it after `make pdf` on a fresh
clone. `make package` runs verification and checks each ZIP member against the
workspace. After source changes, rebuild/review the PDF if affected and repackage.

Overrides: `PDF_PYTHON=...`, `PDF_OUTPUT=...`, `PDFTOPPM=...`, `ZIP_OUTPUT=...`.
Packaging always includes the canonical PDF under `dist/pdf/`. Environments,
caches, previews, local secrets and the original assignment PDF are excluded.

## Git and documentation

Commit source/configuration, examples, fonts and documentation. `.gitignore`
excludes `.venv/`, `build/`, `dist/`, Python caches, editor files and local secrets.
Generated submission artifacts can be shared separately from the source checkout.
Nothing has been pushed or published by these tools.

Use `make help` for all commands. Planning shortcuts include `make plan`,
`make pilot-plan`, `make ops-plan`, `make client-update`, `make checklist` and
`make status`. `make check-estimates` checks fictional planning arithmetic, not
vendor rates or client agreement. `make check-docs` checks tracking and local
Markdown links, not semantic completeness.

The [layout revision](docs/evidence/LAYOUT_REVISION.md) records current paths and
verification. Earlier evidence files preserve phase checkpoints; source paths
have been updated for navigation, and their old hashes are historical.

## Limitations and attribution

All policies, retailer details and tickets are fictional. The CLI writes no
persistent logs; terminal output can still be redirected, so use synthetic IDs.
This slice does not establish production retrieval/model accuracy, privacy
compliance, adversarial robustness, review enforcement, service improvement or
operating cost. Production controls and management activities are proposed
plans. See the [operating plan](docs/planning/OPERATIONS_PLAN.md).

The coding assistant implemented and verified the recorded work. Candidate
personal execution/review has not been claimed. The six-hour schedule is a work
budget; actual focused elapsed time was not independently tracked.
