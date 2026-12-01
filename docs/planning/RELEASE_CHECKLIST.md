# Reusable AI drafting pilot release and handover checklist

Template status: unexecuted. Unchecked boxes represent required future evidence,
not failures already observed. Another team should copy this file into its
project, replace the fields, adapt categories/limits, assign real owners/backups,
and attach dated evidence to each checked item. Do not inherit Mali Home's
fictional approvals or treat this assignment's mock checks as production approval.

## Release record

| Field | Fill before use |
| --- | --- |
| Service / client / pilot cohort | ... |
| Release ID and artifact hash | ... |
| Application / model / configuration / KB versions | ... |
| Scope and approved knowledge owner / deputy | ... |
| Technical owner / backup; QA reviewer | ... |
| Client decision owner; privacy/security contact | ... |
| Operating window and support availability | ... |
| Budget cap, reserved closeout cost, current forecast | ... |
| Baseline definitions, targets, sample/maturity rules | ... |
| Prior approved artifact / disable procedure / incident channel | ... |
| Decision date, evidence links, approvers | ... |

## Before launch: technical owner gathers, QA verifies, client approves

- [ ] Scope/exclusions, comparison cohorts, business clock, and both success
  criteria agreed; unknowns and baseline gaps recorded (Product + client lead).
- [ ] Current approved evidence has owner, version, and change audit; conflicting,
  missing, stale, and unapproved evidence routes manually (technical owner).
- [ ] Setup instructions reproduced; artifact/config/KB hashes recorded; correct
  source and missing-evidence checks pass (technical backup).
- [ ] Representative production-model evaluation completed separately from mock
  tests, with limits and harmful-case failures reviewed (QA + technical owner).
- [ ] Human review is enforced at send; draft service has no send/refund/order
  permission; source/version visible; no bypass path found (QA).
- [ ] Data minimization, approved processing destination, access/secrets, retention,
  redaction behavior, and deletion owner confirmed (client privacy owner).
- [ ] Minimal telemetry and primary-metric events verified without raw-content
  logging; cost estimates reconciled with actual provider quote (E3 equivalent).
- [ ] Budget and concurrency/request limits include committed spend and closeout;
  alerts and hard boundary demonstrated (technical owner + Product).
- [ ] Disable/manual-fallback rehearsal passes within the agreed recovery target;
  queued/stale drafts handled; previous approved artifacts accessible (backup + QA).
- [ ] Agents trained; junior has buddy; senior-absence coverage/access rehearsed;
  launch is within staffed support hours (manager).
- [ ] Technical owner recommends, QA supplies independent evidence, service lead
  records go/no-go. No checkbox substitutes for an actual launch decision.

## During pilot: attach weekly report and incident evidence

- [ ] Inspect review coverage, reported errors, fallback/error rates, measurement
  completeness, and budget forecast daily (operations owner).
- [ ] QA samples at the agreed rate, including all reported harmful cases; reviews
  happen in the approved ticket system, not raw-content telemetry.
- [ ] Report primary metrics with counts, uncertainty, unresolved ages, maturity,
  and cohort imbalance; separate estimated and incurred costs (Product).
- [ ] Record scope changes and client decisions; auto-send remains excluded unless
  separately evaluated and approved. Maintain owner/backup and coaching checks.
- [ ] On pause trigger: disable drafting/calls, preserve normal manual service,
  invalidate queued suggestions, verify fallback, and notify client owner.
- [ ] Before restart: cause fixed, regression and recovery evidence attached,
  QA review complete, and service lead agrees staged restart.

## Closeout and reuse

- [ ] End enrollment on schedule; keep manual service; stop unnecessary paid work.
- [ ] Mature each reopening observation for seven days after resolution; disclose
  unresolved/right-censored cases. Hold expansion if evidence is incomplete.
- [ ] Record expand/hold/stop decision against agreed criteria and realistic
  operating cost; scope/price any extension separately (client lead).
- [ ] Handover includes run/test commands, approved versions, open defects,
  support owners/backups, cost report, incident procedure, and known limitations.
- [ ] Assign deletion date/owner, remove temporary access, reconcile final bills,
  and verify deletion when due; record any time-limited incident hold.
- [ ] Capture one reusable improvement and explain adaptations for the next team.

For this repository, start with `make setup`, `make demo`, and `make test` for
the fictional slice. See `OPERATIONS_PLAN.md` for proposed owners and procedures.
Production integrations require their own evaluation and recovery evidence;
the checklist is designed to make those gaps visible before release.
