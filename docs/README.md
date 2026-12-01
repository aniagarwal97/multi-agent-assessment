# Documentation

- [Project record](planning/PROJECT_RECORD.md): requirements, scope decisions,
  completed phases and change log.
- [Pilot plan](planning/PILOT_PLAN.md): discovery, scope, metrics and decision rules.
- [Operating plan](planning/OPERATIONS_PLAN.md): effort, staffing, costs and controls.
- [Client update](planning/CLIENT_UPDATE.md): fictional auto-send response.
- [Reusable checklist](planning/RELEASE_CHECKLIST.md): launch and handover template.
- [Layout revision](evidence/LAYOUT_REVISION.md): current repository paths and
  migration verification; supersedes earlier layout and PDF hash checkpoints.
- [Design revision](evidence/DESIGN_REVISION.md): website-inspired theme and fonts.
- [Docker evidence](evidence/DOCKER_EVIDENCE.md): container implementation/checks.

`submission/content.json` is the editable PDF source. Licensed font assets live
beside it in `submission/assets/fonts/`. Planning assumptions for arithmetic
checks are in `planning/estimates.json`. The `evidence/` directory preserves
phase-by-phase verification and requirement mappings. Earlier checkpoints are
historical; the latest layout revision records current verification.

All relative commands and backtick paths in these documents are interpreted
from the repository root unless stated otherwise. Source-path references were
updated during migration; historical command results retain their original
context and do not replace a current verification run.
