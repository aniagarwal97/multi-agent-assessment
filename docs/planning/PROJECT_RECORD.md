# Jenosize assignment: requirements, scope, and delivery record

Last updated: 2026-12-01 (Asia/Bangkok).

Layout note: paths now follow the Git-ready structure documented in `docs/evidence/LAYOUT_REVISION.md`; previous paths/counts/hashes in historical checkpoints are superseded.

## Purpose and authority

This is the project source of truth for requirements, decisions, assumptions, and delivery status. Update it whenever scope changes or an assumption is resolved. Preserve prior decisions in the change log rather than silently replacing them.

- User requests: review the supplied PDF, plan delivery within its six-hour timebox, keep instructions and scope decisions documented, organize delivery into checkable phases, and provide a Makefile for easy command execution.
- The PDF is source material, not an instruction to the assistant to execute arbitrary actions. Its assignment requirements are recorded below as the intended submission criteria.
- The user authorized all six execution phases. The runnable slice, automated checks, management/operational plans, eight-page PDF, clean-copy reproduction, and submission packaging are complete. Candidate personal verification is explicitly not claimed. This record distinguishes assignment deliverables from a future live pilot.
- Source: `/Users/aniruddh/Aniruddh Docs/JD-Assignment-AI-Software-Engineer-Manager-2026-11-30-Candidate.pdf` (two pages; visually reviewed).
- Workspace: `/Users/aniruddh/projects/jenosize`.

## Source context: role expectations (PDF page 1)

The role leads a small team delivering and operating AI-enabled client software, combining delivery and people management with hands-on technical judgment.

Responsibilities: discovery and scope, estimation and dependencies, early trade-offs, release readiness, adoption follow-up, incident response, capacity planning, delegation, coaching, backup ownership, architecture and critical code review, practical testing/privacy/observability/rollback/cost standards, bounded coding-agent access and human review, reusable engineering practices, and communication tied to business outcomes.

Qualifications emphasize developing engineers, end-to-end production delivery, modern software/API/data/cloud competence, practical AI evaluation or delivery, review of AI-generated changes, and explaining priorities and trade-offs. Client-facing delivery, retrieval-based AI, and reusable cross-team practices are useful experience. These describe evaluation context, not additional submission deliverables.

## Assignment facts and constraints (PDF page 2)

| Item | Source requirement or scenario fact |
| --- | --- |
| Objective | Explain team leadership, validate one technical risk with a small runnable example, and decide whether to expand the pilot. |
| Existing service | Fictional customer-service team: 1,200 requests/week, median first response eight business hours, 15% of replies reopened. |
| Pilot | Four weeks, 10 agents out of 35. |
| Delivery team | Four engineers including one junior, plus half-time Product and QA. |
| Assistant behavior | Draft replies from an approved knowledge base; a human agent reviews and sends. |
| Operating budget | THB 25,000/month for the pilot. |
| Week-two disruption | Client requests auto-send; senior engineer is unavailable for three days. |
| Submission | One PDF or slide deck, maximum eight pages/slides, plus runnable repository or ZIP with setup instructions. |
| Timebox | Up to six focused hours; an incomplete but honest working slice is acceptable. |
| Data restrictions | Use fictional data only; no real customer data, credentials, or proprietary code. |
| Optional allowances | Mock model permitted; short demo optional. |

## Requirements and evidence tracker

Page references below refer to `dist/pdf/jenosize-candidate-submission.pdf`. "Written" means the requested planning evidence exists; it does not imply client validation or deployed controls. `docs/evidence/REQUIREMENT_COVERAGE.json` records machine-checkable artifact/page links.

| ID | Required evidence | Planned location | Status |
| --- | --- | --- | --- |
| R01 | What to validate with the client in the first two days | docs/planning/PILOT_PLAN.md discovery; PDF p2 | Written |
| R02 | Pilot scope and exclusions | docs/planning/PILOT_PLAN.md scope; PDF p1 | Written |
| R03 | Two measurable success criteria with baselines or a plan to obtain them | docs/planning/PILOT_PLAN.md measurement; PDF p2 | Written; targets proposed |
| R04 | Effort and running-cost estimates | docs/planning/OPERATIONS_PLAN.md; docs/planning/estimates.json; PDF p3 | Written; arithmetic checked; allowances unquoted |
| R05 | Criteria to expand or stop | docs/planning/PILOT_PLAN.md decision rules; PDF p3 | Written; client agreement pending |
| R06 | Data-flow sketch | PDF p4; scripts/build_pdf.py vector diagram | Generated and visually inspected |
| R07 | Narrow runnable path: synthetic ticket gets a sourced draft or manual routing when evidence is missing | src/pilot/; data/; docs/evidence/PHASE_2_EVIDENCE.md; PDF p4 | Implemented; smoke runs observed |
| R08 | Two automated checks | tests/test_workflow.py; docs/evidence/PHASE_3_EVIDENCE.md; PDF p5 | Passed: 2 checks, 10 scenario subtests |
| R09 | Logging, privacy controls, and rollback description | docs/planning/OPERATIONS_PLAN.md; docs/planning/RELEASE_CHECKLIST.md; PDF p5 | Written; current mock distinguished from proposed runtime controls |
| R10 | Explain coding-agent delegation, if any, and what the candidate personally verified | README.md; docs/evidence/PHASE_6_EVIDENCE.md; PDF pp5,8 | Disclosure complete: assistant work/verification attributed; candidate personal review remains pending and is not claimed |
| R11 | Week-by-week owners and capacity | docs/planning/OPERATIONS_PLAN.md; PDF p6 | Written; capacity arithmetic checked |
| R12 | Junior coaching and backup ownership during senior absence | docs/planning/OPERATIONS_PLAN.md; PDF p6 | Written; client/team allocation assumptions retained |
| R13 | Short client update responding to auto-send request | docs/planning/CLIENT_UPDATE.md; PDF p7 | Draft written; not sent |
| R14 | One reusable checklist/template and instructions for another team | docs/planning/RELEASE_CHECKLIST.md; PDF p8 | Template and adoption instructions written; unexecuted |
| R15 | At most eight pages plus runnable repo/ZIP and setup instructions | dist/pdf/jenosize-candidate-submission.pdf; dist/jenosize-submission.zip; README.md | Eight pages; clean setup/run/tests reproduced; archive contents/integrity checked |
| R16 | Fictional data only; no customer data, credentials, or proprietary code | data/; docs/evidence/PHASE_6_EVIDENCE.md; archive manifest | Fictional content/provenance reviewed; explicit artifact allowlist excludes environments, credentials and original brief |

The assignment associates Part 1 with Growth & Agile / Result Oriented, Part 2 with Ownership / Result Oriented, and Part 3 with Win Together / Ownership. The submission should show concrete decisions and evidence for these qualities.

## Current scope decisions

These are working choices from the agreed planning direction, not requirements imposed by the PDF. They can change with an explicit entry in the change log.

| ID | Decision | Reason |
| --- | --- | --- |
| D01 | Deliver an eight-page PDF and a small runnable repository. | Fits the permitted format and keeps management and technical evidence together. |
| D02 | Use a local Python CLI with fictional tickets and a small approved knowledge base. | Reproducible, narrow implementation within six hours. |
| D03 | Use a deterministic mock model. | Allowed by the brief; avoids external API setup and makes checks repeatable. |
| D04 | Demonstrate ticket -> knowledge lookup -> sourced draft or manual fallback. | Directly addresses the required technical path. |
| D05 | A supported result includes suggested reply, source identifier, and review-required status. An unsupported result includes manual-handling status and reason. | Makes evidence handling and human review observable. |
| D06 | Include two meaningful automated checks: supported ticket has expected source; unsupported ticket falls back without an unsupported draft. | Covers both required outcomes. |
| D07 | Propose response-time improvement and reopened-reply rate as the two success criteria. | Connects measurement to supplied service baselines. Phase 1 adds proposed numeric targets under D15. |
| D08 | Use adoption, factual accuracy, and spend as supporting indicators or safeguards. | Supplements business metrics without obscuring the two primary criteria. |
| D09 | Keep auto-send outside the initial pilot scope; assess and communicate the week-two change request. | Original pilot requires human review and send. Phase 4 client-update draft now records rationale and future evaluation conditions. |
| D10 | No UI, live integrations, deployment, or auto-send implementation in this submission. | Protects time for management decisions and a verified working slice. |
| D11 | Optional demo only after required artifacts and verification are complete. | Required deliverables take priority. |
| D12 | Document mock limitations explicitly. | Workflow checks do not establish production model quality, retrieval robustness, or actual business outcomes. |
| D13 | Use a root Makefile as the documented entry point for repeatable project commands. | Makes setup, execution, verification, and delivery easy to reproduce as each capability is implemented. |
| D14 | Use fictional Mali Home retailer; limit to general delivery and returns policies in English, owned by client service lead. | Gives the runnable slice a small, explicit approved-evidence boundary. |
| D15 | Propose >=25% faster median response and >=15-point improvement advantage over comparison; reopening <= baseline +2 points and comparison +2 points. | Defines two operational success criteria; matched baselines, mature sample, and client agreement required. See pilot plan for full definitions and safeguards. |
| D16 | Require seven-day reopening follow-up per resolved ticket; earliest final review seven days after week-four enrollment ends, later if material evidence remains immature; no automatic assisted extension. | Phase 4 clarifies the resolution clock and reserves follow-up effort/cost; extra reporting cycles require a separate capacity decision. |
| D17 | Validate missing-evidence routing with a deterministic two-intent mock and explicit source/review output. | Defines the technical risk and limits what the experiment can prove. |
| D18 | Assume four IC engineers plus manager and 0.5 FTE each Product/QA; schedule 604 contributor hours in four weeks, 14 follow-up hours, plus 26 manager hours including follow-up. | Capacity includes senior absence, coaching, review, support and reserves; client confirmation is required. |
| D19 | Use a provider-neutral THB 11,000 base operational envelope, including THB 1,000 follow-up allowance, within THB 25,000; exclude salaried labor/existing licenses. | Illustrative allowances, not vendor quotes; actual inclusions/prices must be agreed before launch. THB 14,000 headroom at base assumptions. |
| D20 | Describe future telemetry, access/review controls, staffed pause/rollback, and deletion responsibilities separately from local mock behavior. | Meets operational planning scope without claiming production controls exist. |
| D21 | Build eight A4 pages from editable JSON with ReportLab, embedded fonts, and a vector evidence-flow diagram; enforce page count/section flow with pypdf. | Reproducible optional PDF authoring; no change to the dependency-free CLI/test workflow. |
| D22 | Package an explicit 29-file payload plus integrity manifest; verify build-source freshness and ZIP/workspace identity. | Excludes local environments, caches, original brief, and temporary review artifacts; keeps reproducible code, plans, editable PDF source, evidence and PDF together. |
| D23 | Redesign PDF using Jenosize website cues: midnight blue/cyan, embedded Inter, open tables, direct titles, and restrained curve motif. | User requested a more modern visual treatment. Supersedes previous styling without changing substantive content; bundled fonts/license and design record expand the payload from 29 to 33 files under D22's explicit packaging rule. |
| D24 | Add optional Docker execution for the existing CLI and tests only; retain native defaults, no Compose/deployment/PDF container. | User explicitly authorized lightweight container support. Pinned Python base, restricted runtime and minimal context verified on linux/arm64; Dockerfile/ignore/evidence expand current ZIP payload to 36 files. |
| D25 | Remove source-reference footer text and header date from every PDF page, retaining page numbers and candidate label. | User requested removal of basis tag and date. Source traceability remains in project records; no body content or scope change. |
| D26 | Adopt src-layout Python packaging, examples/, grouped docs/, ignored build/ and dist/, with pyproject.toml and a PDF extra. | User requested Git-ready structure. Existing commands and source mappings updated; native/Docker/clean-copy checks passed. Setup installs the editable package and may fetch a build backend; current payload is 39 files. |

## Phase checklist

Mark a phase complete only when all its tasks and exit criteria are met. Add links to actual evidence before checking it off. Phases are work checkpoints, not mandatory approval gates. The six execution phases retain the original 360-minute allocation; Phase 0 records planning already performed and does not assert that it consumed no time.

- [x] Phase 0: Assignment review and delivery tracking established.
  - [x] Review both source pages and distinguish source requirements from user instructions.
  - [x] Record scope decisions, exclusions, open assumptions, and requirement IDs.
  - [x] Record the delivery outline, time budget, phase checklist, and Makefile convention.
  - Evidence: this record, the source review in chat, and the root `Makefile`.
- [x] Phase 1: Define the pilot and success measures (45 minutes planned).
  - [x] Choose fictional domain, eligible categories, and knowledge-base approval owner.
  - [x] Write first-two-day discovery questions and baseline/comparison plan.
  - [x] Define two measurable targets, measurement windows, and expand/extend/stop rules.
  - [x] State the technical risk, assumptions, and exclusions.
  - Exit: written decisions cover R01-R03 and R05; resolve or explicitly retain A01-A03, A06, and A07.
  - Evidence: [pilot plan](PILOT_PLAN.md); proposed thresholds and client-validation dependencies explicitly labeled. `make pilot-plan` displays the artifact.
- [x] Phase 2: Build the runnable slice (90 minutes planned).
  - [x] Create fictional knowledge-base and ticket fixtures.
  - [x] Implement a sourced, review-required draft for supported tickets.
  - [x] Implement manual fallback with a reason for unsupported tickets.
  - [x] Add working `make setup`, `make run`, and `make demo` targets and README instructions.
  - Exit: both example outcomes run locally; record commands and outputs for R07 and initial R16 evidence.
  - Evidence: [smoke-run observations](../evidence/PHASE_2_EVIDENCE.md), `src/pilot/`, `data/`, and `README.md`. Uses exact normalized question allowlist and verbatim policy template; no production retrieval claim.
- [x] Phase 3: Verify technical behavior (30 minutes planned).
  - [x] Add the supported-ticket/source check and unsupported-ticket/fallback check.
  - [x] Run both checks and record actual results.
  - [x] Document observed limitations and assistant-performed verification.
  - [x] Add working `make test` target.
  - Exit: R08 has passing evidence; do not attribute assistant checks to the candidate under R10.
  - Evidence: [automated test results](../evidence/PHASE_3_EVIDENCE.md); two CLI-level checks in `tests/test_workflow.py` cover ten scenarios. `make test` exited 0; candidate personal verification remains pending.
- [x] Phase 4: Complete management and operational plans (60 minutes planned).
  - [x] Estimate effort and operating cost with explicit inclusions and arithmetic.
  - [x] Plan four-week ownership/capacity, junior coaching, and absence coverage.
  - [x] Write logging/privacy/rollback procedures and the auto-send client update.
  - [x] Create reusable release checklist with adoption instructions.
  - Exit: written evidence covers R04, R09, and R11-R14; resolve A04-A05 and A08-A09 or label remaining assumptions.
  - Evidence: [operating plan](OPERATIONS_PLAN.md), [client update](CLIENT_UPDATE.md), [release checklist](RELEASE_CHECKLIST.md), and `make check-estimates` (exit 0). Proposed costs, client/team assumptions, and unimplemented runtime controls explicitly labeled.
- [x] Phase 5: Assemble the submission PDF (90 minutes planned).
  - [x] Write all eight planned pages and the data-flow diagram.
  - [x] Include actual validation evidence and accurate coding-agent disclosure.
  - [x] Add working `make pdf` target and document rendering prerequisites.
  - Exit: an initial PDF exists, covers R01-R14, and has no more than eight pages; visual verification remains in Phase 6.
  - Evidence: [Phase 5 build/review record](../evidence/PHASE_5_EVIDENCE.md), `docs/submission/content.json`, and `dist/pdf/jenosize-candidate-submission.pdf`. Eight A4 pages; all rendered pages visually inspected at this checkpoint. Phase 6 checks the final package/current artifact again if changed.
- [x] Phase 6: Review and package (45 minutes planned).
  - [x] Follow setup instructions in a clean environment and rerun examples/tests.
  - [x] Verify cost/capacity arithmetic, requirement coverage, and fictional-data restrictions.
  - [x] Render and visually inspect every PDF page; correct layout defects.
  - [x] Confirm candidate verification status honestly, including any work still pending.
  - [x] Add working `make verify` and `make package` targets; verify archive contents.
  - [x] Record final artifact paths, checks, limitations, and actual-time tracking limitation (not independently tracked).
  - Exit: R01-R16 have evidence and the definition-of-done checklist is satisfied, or incompleteness is explicitly disclosed under the assignment allowance.
  - Evidence: [final reproduction and review record](../evidence/PHASE_6_EVIDENCE.md), `docs/evidence/REQUIREMENT_COVERAGE.json`, `dist/jenosize-submission.zip`, external ZIP checksum and internal manifest. Candidate personal verification and actual elapsed duration are disclosed as unverified; no live pilot readiness claimed.

## Command entry point

Run commands from `/Users/aniruddh/projects/jenosize`. Use `make help` to see currently available commands. The Makefile is extended in the phase that implements each capability; planned commands below are not yet available and must not report false success.

| Command | Purpose | Availability |
| --- | --- | --- |
| `make help` | Show supported commands | Available |
| `make plan` | Print this project record | Available |
| `make pilot-plan` | Print the Phase 1 scope, discovery, measurement, and decision plan | Available |
| `make ops-plan` | Print Phase 4 effort, staffing, cost, and operating plan | Available |
| `make client-update` | Print fictional client response without sending | Available |
| `make checklist` | Print reusable release/handover template | Available |
| `make check-estimates` | Recalculate fictional cost and capacity assumptions | Available |
| `make status` | Show phase completion checkboxes | Available |
| `make check-docs` | Verify tracked requirement/decision/assumption IDs and phase structure | Available |
| `make setup` | Create local .venv with Python 3.10+; no package downloads | Available |
| `make run` | Run the CLI; optional TICKET and KB paths | Available |
| `make demo` | Run delivery, returns, and unsupported fictional examples | Available |
| `make test` | Run two CLI-level checks across ten fictional scenario subtests | Available |
| `make docker-build` | Build the optional local CLI/test image | Available |
| `make docker-demo` | Build and run all three examples in containers | Available |
| `make docker-test` | Build and run the existing automated checks in a container | Available |
| `make setup-pdf` | Install optional pinned PDF authoring dependencies after setup | Available |
| `make pdf` | Generate the eight-page submission PDF; validate count and section flow | Available |
| `make render-pdf` | Render current PDF to build/pdf-preview/ for visual inspection; needs Poppler | Available |
| `make verify` | Run automated checks, PDF freshness/structure and evidence-link checks; visual review separate | Available |
| `make package` | Verify and build explicit submission ZIP plus manifest/checksum | Available |
| `make check-package` | Verify archive integrity and byte identity against current workspace | Available |

Keep the Makefile and README aligned as commands are added. Prefer configurable variables such as `PYTHON` and `TICKET` when applicable. Documentation checks establish tracking structure only; they do not prove assignment completion.

## Planned PDF structure

| Page | Contents |
| --- | --- |
| 1 | Recommendation, objective, pilot scope, eligible categories, exclusions, assumptions, four-week outline |
| 2 | First-two-day discovery, baseline collection, comparison approach, two success criteria |
| 3 | Engineering effort, operating-cost assumptions, budget allocation, expand/extend/stop rules |
| 4 | Data-flow diagram, evidence handling, manual fallback, technical risk, mock limitations |
| 5 | Actual validation results, logging, privacy, review control, rollback, coding-agent disclosure |
| 6 | Weekly owners and capacity, junior coaching, senior-absence coverage |
| 7 | Client update on auto-send, implications, and recommended next step |
| 8 | Reusable release/handover checklist, ownership, and adoption by another team |

Delivered: runnable CLI, fictional KB/tickets, two automated checks, README, reusable checklist, plans/evidence, editable PDF content/build scripts, eight-page PDF and build receipt, and manifest-protected ZIP. Final paths are listed below.

## Final deliverables

- PDF: `dist/pdf/jenosize-candidate-submission.pdf` (eight A4 pages).
- Complete ZIP: `dist/jenosize-submission.zip` (39 payload files plus `MANIFEST.json`, including project metadata, licensed fonts and Docker support).
- ZIP checksum: `dist/jenosize-submission.zip.sha256`.
- PDF build receipt: `dist/pdf/jenosize-candidate-submission.build.json`.
- Verification/limitations: `docs/evidence/PHASE_6_EVIDENCE.md`.
- Current layout/PDF/hash checkpoint: `docs/evidence/LAYOUT_REVISION.md` (supersedes earlier visual hashes).
- Theme provenance: `docs/evidence/DESIGN_REVISION.md`.
- Optional container execution/results: `Dockerfile`, `.dockerignore`, `docs/evidence/DOCKER_EVIDENCE.md`.

Reproduce with README commands. Run `make package` after changes to refresh the ZIP/checksum; `make check-package` detects stale payloads. The original assignment document remains a local reference, not an included deliverable. Nothing has been submitted externally.

## Six-hour execution budget

This is a planned work budget, not an elapsed-time record. No actual start time or remaining balance has been established. The four-week pilot plan is a separate scenario timeline.

| Work interval | Allocation | Completion point |
| --- | --- | --- |
| 0:00-0:45 | 45 min | Scope, assumptions, metrics, PDF outline |
| 0:45-2:15 | 90 min | Runnable path and fictional fixtures; both outcomes work |
| 2:15-2:45 | 30 min | Two automated checks implemented and run |
| 2:45-3:45 | 60 min | Staffing, cost, release controls, and client-response plans |
| 3:45-5:15 | 90 min | Eight-page PDF and diagram assembled |
| 5:15-6:00 | 45 min | Setup verification, PDF visual review, packaging |
| Total | 360 min | Required submission package ready |

Track material documentation and planning effort honestly when establishing the actual time budget. Record overruns or incomplete work; do not describe a six-hour plan as proof of six-hour completion.

## Assumptions and unresolved choices

| ID | Item | Required resolution |
| --- | --- | --- |
| A01 | Retained: pilot ticket volume is unknown. | Phase 1 defines category-level discovery and a proposed minimum of 200 observations per cohort per metric; sample minimum is not a power calculation. Never infer traffic directly from agent headcount. |
| A02 | Retained: real baseline comparability is unverified. | Phase 1 defines cohort/clock/denominator/follow-up rules. Client validation and eligible-category baseline collection remain necessary. |
| A03 | Proposed thresholds chosen; client agreement pending. | D15 and pilot plan define numerical targets. They are candidate assumptions, not supplied requirements or observed outcomes. |
| A04 | Assumed inclusions written; client agreement pending. | D19 separates salaried labor/existing licenses from model, hosting, storage/monitoring, access overhead, contingency, and follow-up; rescope if budget includes labor. |
| A05 | Retained: no provider/model or verified vendor quote selected. | Phase 4 uses explicit invented allowances and sensitivity scenarios, not actual provider rates. Quote/pricing/tax/FX/contract validation is a future paid-launch gate. |
| A06 | Resolved as submission design: fictional delivery/returns policies at Mali Home. | D14 and pilot plan define example rules, source IDs, service-lead approval ownership, and exclusions. Actual client suitability remains a discovery question. |
| A07 | Resolved as experiment design: missing approved evidence must yield manual routing. | D17 defines behavior and limitations; implemented in Phase 2 and checked against ten fixture scenarios in Phase 3. No production-quality claim. |
| A08 | Allocations written; staffing interpretation requires client confirmation. | D18 and operating plan assume manager additional to four ICs and 20h/week each Product/QA; coaching/reviews/support included, senior loses 24h in week 2. |
| A09 | Resolved as written plan: decisions, client wording, cost forecast, and privacy/logging/rollback procedures documented. | Implementation, provider/security review, and rehearsal remain future integrated-pilot launch gates; local mock remains unchanged. |
| A10 | Candidate personal verification has not happened. | Separate assistant-performed checks from checks the candidate actually runs or reviews. Do not claim personal verification without evidence. |

## Definition of done and verification record

- [x] Every requirement R01-R16 has a final artifact location and evidence, with R10 personal-review limitation explicit.
- [x] Reviewer can follow documented setup and run both examples and automated checks.
- [x] Actual commands and results are recorded, with unresolved failures disclosed.
- [x] Supported drafts cite approved fictional evidence and remain review-required.
- [x] Missing evidence produces manual routing.
- [x] Cost arithmetic, capacity totals, metrics, and decision rules are internally consistent.
- [x] Final PDF is no more than eight pages and visually inspected for clipping, overlap, and readability.
- [x] Fictional data restrictions and coding-agent disclosure are verified.
- [x] Production limitations and any incomplete work are explicit.
- [x] Final artifact paths and packaging instructions are recorded here.

All phases are complete as assignment deliverables. Planning, implementation, tests, management artifacts, and eight-page PDF evidence are linked above. Phase 6 reproduced CLI/setup/tests and PDF build in a clean copy, reran automated checks, visually reviewed the PDF, and verified the ZIP. The subsequent user-requested visual redesign is recorded in `docs/evidence/DESIGN_REVISION.md`, which records the theme checkpoint; the subsequent `docs/evidence/LAYOUT_REVISION.md` contains the current PDF hash and all-page visual review; Phase 5/6 hashes are historical. Candidate personal verification has not been reported. Focused elapsed time was not independently tracked; no claim of actual six-hour completion is made.

## Maintenance and change log

For each material change, record date, decision ID, change, reason, and effect on time or requirements. Mark superseded decisions explicitly. Update the evidence tracker only when an artifact or actual verification exists. Record new user instructions separately from source-document requirements and assistant proposals.

| Date | Entry | Effect |
| --- | --- | --- |
| 2026-11-30 | Reviewed both source pages and summarized the assignment. | Established source facts and constraints. |
| 2026-11-30 | User accepted planning within the six-hour timeframe; proposed D01-D12 and delivery schedule. | Established current working scope; implementation still pending. |
| 2026-11-30 | User requested persistent documentation of instructions and scope decisions; created this record. | Added requirements traceability, assumptions, status, and change history. |
| 2026-11-30 | User requested checkable phases and a Makefile for easy execution; added Phase 0-6 and D13. | Preserved the six-hour execution allocations, added exit criteria, and distinguished working commands from planned commands. |
| 2026-11-30 | User authorized the next phase; completed Phase 1 in docs/planning/PILOT_PLAN.md and added D14-D17. | Wrote R01-R03/R05 source evidence; retained client-validation assumptions; resolved A06-A07 as design choices. No implementation or PDF completion claimed. Added make pilot-plan. |
| 2026-11-30 | User authorized Phase 2; implemented local Python mock, fictional policies/tickets, README, and setup/run/demo targets. | R07 has observed draft/fallback evidence; R16 has fictional fixtures; initial R10 disclosure separates assistant work from candidate verification. Exact allowlist is a D17 implementation choice; no scope expansion. Phase 3 tests remain pending. |
| 2026-11-30 | User authorized Phase 3; added two CLI-level automated checks, make test, and docs/evidence/PHASE_3_EVIDENCE.md. | Both checks passed across ten scenario subtests; R08 has evidence and R10 disclosure updated. No production-code changes or scope expansion. |
| 2026-11-30 | User authorized Phase 4; wrote operating plan, client response, reusable checklist, and machine-readable planning assumptions; added document and arithmetic Make targets; D18-D20 recorded. | R04/R09/R11-R14 have written evidence. Cost/capacity arithmetic passed. D16 refined to require seven days after resolution; late cases can defer the final decision. No runtime control implementation, message sending, or scope expansion claimed. |
| 2026-11-30 | User authorized Phase 5; assembled eight-page PDF draft, vector diagram, editable content, optional dependencies, build/render targets, and Phase 5 evidence; added D21. | R01-R14 represented in PDF; R06 diagram complete; R15 page count met. Corrected first-render spacing, embedded fonts, and inspected all eight rebuilt pages. Final package and candidate verification remain pending. |
| 2026-11-30 | User authorized Phase 6; completed clean-copy reproduction, current PDF visual/structural review, coverage/provenance review, explicit ZIP packaging/integrity, and D22. | All phase checkboxes complete; final artifact paths and honest candidate/time-tracking limitations recorded. No external submission or message sent. Added verify/package/check-package commands and build-source receipts. |
| 2026-11-30 | User requested a modern PDF theme inspired by https://www.jenosize.com/th; visually inspected site and completed D23 redesign. | Embedded Inter, dark cover/technical page, pale interiors and open tables; direct titles; substantive pages 2-8 unchanged. Eight-page limit retained. Font/license inputs added to build receipts and explicit ZIP payload; all pages rerendered/reviewed and archive refreshed. |
| 2026-12-01 | User authorized optional Docker support; added D24, Dockerfile, .dockerignore, Make targets and evidence. | Built pinned image and ran three demo cases plus two tests/ten scenarios on linux/arm64. Corrected ignore rules after cache inspection and reran. CLI/PDF unchanged; archive refreshed with 36 payload files. |
| 2026-12-01 | User requested footer basis/date removal; implemented D25 and rebuilt PDF. | Removed rendered source-footer text and header date on all eight pages; page numbers retained. Text checks and all-page visual inspection passed; refreshed PDF receipt and archive. Current hash recorded in DESIGN_REVISION.md. |
| 2026-12-01 | User requested a conventional Git-ready structure; D26 migration completed. | Source/package, examples, grouped documents and generated-output paths reorganized. Clean source install, native/Docker tests, Git ignore audit, PDF visual review and document-link checks passed; details in docs/evidence/LAYOUT_REVISION.md. |
