# Reusable launch and handover checklist

This is an unused template for a future AI reply-drafting pilot. Unchecked boxes
show work that still needs evidence; they do not mean a failure has occurred.

To reuse it, copy the file into your project, fill in the details, adjust the
scope and limits, and name the people responsible and their backups. Add dated
evidence before checking each box. Mali Home is fictional: its example data and
tests do not give another project approval to launch.

## Project details

| Detail | Fill in before use |
| --- | --- |
| Service, client and pilot group | ... |
| Release ID and file fingerprint (hash) | ... |
| Application, model, settings and policy-library versions | ... |
| Included work, approved policy owner and backup | ... |
| Technical owner, backup and quality assurance (QA) reviewer | ... |
| Client decision owner and privacy/security contact | ... |
| Operating hours and support availability | ... |
| Spending limit, reserved closing cost and current forecast | ... |
| Starting measurements, targets, minimum counts and follow-up period | ... |
| Previous approved version, pause steps and incident contact channel | ... |
| Decision date, evidence links and approvers | ... |

## Before launch

The technical owner gathers evidence, QA checks it and the client decides
whether to launch.

- [ ] Agree what is included and excluded, which groups will be compared, how
  business hours are counted and both success criteria. Record unknowns and
  missing starting measurements (Product + client lead).
- [ ] Give approved policies an owner and version, and record changes. Missing,
  outdated, conflicting or unapproved policies lead to manual handling
  (technical owner).
- [ ] Have the technical backup follow the setup instructions, record code,
  settings and policy-file hashes, and check both a correct source match and
  missing-source handling.
- [ ] Test the real production model separately from the example. Use realistic
  cases, review harmful failures and state the limits of the results
  (QA + technical owner).
- [ ] Require human review before sending. The drafting service cannot send
  replies, issue refunds or change orders. Show the source and version, and
  check that review cannot be bypassed (QA).
- [ ] Confirm what data is needed, where it may be processed, who has access,
  how secrets and sensitive text are protected, how long data is kept and who
  deletes it (client privacy owner).
- [ ] Check that monitoring captures the measurements needed without saving raw
  ticket content. Compare estimated costs with an actual provider quote
  (operations owner, equivalent to E3 in the PDF).
- [ ] Demonstrate alerts and spending limits. Include costs already committed,
  the cost of closing the pilot, and limits on simultaneous requests and total
  requests (technical owner + Product).
- [ ] Rehearse pausing drafts and returning to manual service within the agreed
  recovery time. Handle queued or outdated drafts and keep the previous approved
  version available (technical backup + QA).
- [ ] Train service staff, give the junior engineer a buddy, and rehearse coverage
  and access during the senior engineer's absence. Launch during staffed support
  hours (manager).
- [ ] Have the technical owner recommend a decision, QA provide an independent
  check and the service lead record whether to launch. Completing this checklist
  does not replace that decision.

## During the pilot

Attach weekly reports and records of any incidents.

- [ ] Check human-review coverage, reported errors, manual-handling and error
  rates, missing measurements and the cost forecast daily (operations owner).
- [ ] Have QA review the agreed sample and every reported harmful case in the
  approved ticket system. Keep raw ticket content out of monitoring logs.
- [ ] Report the main measures with counts, uncertainty, unresolved-ticket ages,
  completed follow-up periods and differences between the comparison groups.
  Show estimated and actual costs separately (Product).
- [ ] Record scope changes and client decisions. Keep automatic sending excluded
  unless separately tested and approved. Check backup coverage and junior coaching.
- [ ] When a pause condition is met, stop drafts and model calls, keep manual
  service running, cancel queued suggestions, check manual handling and notify
  the client owner.
- [ ] Before restarting, fix the cause, repeat relevant tests and the recovery
  rehearsal, attach the results, complete QA review and obtain the service lead's
  agreement to restart in stages.

## Finish and hand over

- [ ] Stop adding pilot tickets on schedule, keep manual service available and
  stop unnecessary paid work.
- [ ] Allow seven days after each ticket is resolved to check whether it reopens.
  Report unresolved tickets and tickets whose full follow-up period is not yet
  available. Delay expansion if evidence is incomplete.
- [ ] Record whether to expand, hold or stop using the agreed criteria and
  realistic running costs. Agree the scope and price of any extension separately
  (client lead).
- [ ] Hand over run/test commands, approved versions, known problems, support
  owners and backups, costs, incident steps and limitations.
- [ ] Assign the deletion date and owner, remove temporary access, settle final
  bills and verify deletion when due. Record any temporary exception needed for
  an incident investigation.
- [ ] Record one improvement another team can reuse and explain what that team
  must adapt.

For this repository, use `make setup`, `make demo` and `make test` to try the
fictional example. The separate submission PDF proposes owners and procedures.
A live service needs its own model evaluation and recovery checks before launch.
