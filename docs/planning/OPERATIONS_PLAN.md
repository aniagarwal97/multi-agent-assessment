# Phase 4: effort, ownership, cost, and operating controls

Status: written scenario plan, not a deployed system or completed client activity.
All rates, allocations, thresholds, and responsibilities below are proposed
candidate assumptions. The local mock remains unchanged. See `PILOT_PLAN.md` for
scope and primary metrics and `PHASE_3_EVIDENCE.md` for actual test evidence.

## Planning assumptions and launch dependencies

- Four engineers means four individual contributors, with the engineering
  manager additional. Assume five eight-hour workdays/week; the senior loses
  24 hours in week 2. Confirm this interpretation in discovery. If the manager
  is one of the four, replan capacity before committing to this schedule.
- Interpret half-time Product and QA as **each** available 20 hours/week. Their
  actual allocation and other commitments must be confirmed on day 2.
- Client already has a ticket platform, a review/send interface, and reporting
  access. The pilot needs a bounded integration, not a new service desk. Lack of
  these facilities is a scope/capacity blocker, not free extra work.
- The six-hour assignment produces a local mock and a plan. The four-week pilot
  below would require separate integration, representative model/retrieval
  evaluation, authenticated access, and enforced review controls before launch.
  Passing the mock checks alone is insufficient.
- Operating budget excludes salaried delivery labor and existing service-desk
  licenses. This interpretation requires client agreement. If THB 25,000 covers
  all labor too, the proposed staffing is not financially established; rescope
  rather than claiming this estimate fits.

## Capacity and estimated effort (R04, R11, R12)

Hours are planned pilot allocations including implementation, review, coaching,
meetings, support, and handover. Reserve is uncommitted capacity for uncertainty
or other work, not additional deliverables. Never add reserve to promised output.

| Contributor | W1 planned | W2 planned | W3 planned | W4 planned | Four-week planned | Available | Reserve |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E1 senior / technical lead | 32 | 12 | 32 | 32 | 108 | 136 | 28 |
| E2 integration engineer / deputy | 32 | 32 | 32 | 32 | 128 | 160 | 32 |
| E3 evaluation / operations engineer | 32 | 32 | 32 | 32 | 128 | 160 | 32 |
| E4 junior engineer | 28 | 28 | 28 | 28 | 112 | 160 | 48 |
| Engineering subtotal | 124 | 104 | 124 | 124 | 476 | 616 | 140 |
| Product (0.5 FTE) | 16 | 16 | 16 | 16 | 64 | 80 | 16 |
| QA (0.5 FTE) | 16 | 16 | 16 | 16 | 64 | 80 | 16 |
| Contributor total | 156 | 136 | 156 | 156 | 604 | 776 | 172 |

Each normal engineering week has 160 available hours; week 2 has 136. E1's week
2 allocation is 12 of the 16 remaining hours, leaving four hours reserve. E2/E3
each reserve eight hours/week and the junior reserves 12. The junior's allocation
includes learning and paired work; it is not 28 hours of independent output.

The manager additionally reserves six hours/week (24 total) for discovery,
client decisions, prioritization, coaching, and incident coordination, with more
time requiring reprioritization. Client service lead reserves two hours/week;
each of the ten agents reserves a one-hour onboarding session, then reviews
drafts as part of normal ticket handling. These client hours are separate from
the delivery-team table and must be agreed, not assumed free.

### Weekly owners and work

| Week | Outcome | E1 | E2 | E3 | E4 junior | Product and QA |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Baseline/shadow and readiness decision | Architecture, evidence boundary, integration review; hand off deputy duties | Review-only ticket adapter and manual fallback; rehearse disable procedure | Evaluation set, minimal telemetry, cost limits, baseline extraction | Fictional fixtures, checklist, and metric report draft with buddy | Product validates scope/baselines and obtains policy approval; QA independently checks evidence/fallback, privacy, and readiness |
| 2 | Start bounded assistance only if gates pass; absorb absence and change request | 12h available: review early/late in week; no dependency on being reachable while absent | Acting technical owner; support triage, conservative fixes, review junior work | Backup to E2; monitor quality/cost and verify fallback; no risky feature release | Improve fixtures/docs and reproduce triage with E2; no solo production changes | Product sends manager-approved change response and checks routing; QA reviews 20 random drafts plus all reported errors and change fixes |
| 3 | Stabilize and assess value | Review quality gaps and refine within approved scope | Fix integration defects and support agents | Compare metrics, inspect cost/quality and missingness | Maintain evidence report and add reviewed representative cases | Product analyzes cohort balance and usage; QA repeats sampled review and checks corrected issues |
| 4 | Close enrollment and prepare decision/handover | Technical handover and unresolved-risk review | Disable enrollment at end of week; retain normal manual service | Provisional outcome report, cost reconciliation, data-retention setup | Assemble checklist and reproduction notes with buddy review | Product reports provisional outcomes; QA checks denominators/maturity; service lead receives decision timetable |

One-to-one owner/backup mapping: E1/E2 architecture; E2/E3 integration and disable
procedure; E3/E2 telemetry/evaluation; E4/E3 fixtures/docs; Product/manager client
scope and reporting; QA/E3 validation (engineering checks do not replace QA's
independent sign-off); client service lead/nominated client deputy policy
approval. Product's absence does not authorize an engineer to invent policy.

### Coaching and the three-day absence

Reserve two hours of pairing/week for E4 and two hours for the buddy **inside**
their allocations. E1 mentors in week 1; E2 in week 2; E3 in weeks 3-4. E4 owns
fixtures and reporting with acceptance criteria: reproduce both outcomes,
explain the source/fallback boundary, and present a short weekly walkthrough.
Buddy reviews every contribution; manager gives specific feedback in the
scheduled weekly check-in. E4 is never the sole release or incident owner.

Before absence, E1 records known issues, approved versions, access/runbook links,
and decisions; E2 rehearses manual fallback with E3 witnessing. E2 is the deputy
for all three days; E3 is backup. Manager handles client trade-offs and blocks
auto-send. Defer architectural changes until E1 returns; incident fixes remain
possible through E2 + E3/QA review. Do not rely on overtime or contacting E1.

### Follow-up effort outside four-week operation

Reserve a further 4h E2, 6h Product, and 4h QA for outcome maturation, reconciliation,
and final recommendation, plus 2h manager for the decision meeting. Contributor
effort is therefore **604 + 14 = 618 hours**, and manager effort is **24 + 2 = 26
hours**, totaling **644 delivery-team hours** including follow-up. This is an
estimate, not time already spent or a labor quote. Client time is additional.

The earliest final review is seven calendar days after week-four enrollment
ends. Reopening follow-up is measured from each ticket's resolution, not arrival:
late-resolved or unresolved tickets may not be mature then. Product must report
them explicitly and hold expansion if they materially change the conclusion.
The reserve does not buy unlimited analysis: if another reporting cycle is
needed, obtain a new capacity/budget decision; drafting stays disabled.

## Operating-cost envelope (R04)

This is a **provider-neutral planning allowance, not a vendor price quote**.
All values are invented THB assumptions for the scenario, not verified market
rates. No provider/model is selected and no live expenditure is authorized.
The submitted local mock has zero paid API usage and no incremental hosted
service requirement; staff time and the user's existing computer are excluded.

For a possible hosted pilot, assume 1,000 eligible pilot tickets per four weeks
as a sensitivity input, not a traffic forecast or 10/35 allocation. Allow at most
two model attempts per ticket, including retries, and a **THB 0.80 all-in budget
allowance per attempt**. Bound request size (proposed 1,500 input and 300 output
tokens); actual provider, token pricing, exchange rate, taxes, minimum fees,
and limits must be checked before purchasing or launching. This allowance must
be replaced with a priced quote; it does not guarantee feasibility.

| Item | Arithmetic / inclusion | THB |
| --- | --- | ---: |
| Model usage | 1,000 tickets x 2 attempts x 0.80 | 1,600 |
| Hosting | Fixed monthly allowance | 3,000 |
| Storage and monitoring | Includes minimal event storage/alerts; no raw-ticket archive | 1,500 |
| Access/secrets overhead | Incremental infrastructure allowance | 500 |
| Contingency | Unallocated operational variance incl. tax/FX/fees until quoted | 3,400 |
| Post-pilot follow-up | Ring-fenced storage/reporting/closeout allowance; no drafting | 1,000 |
| Total planned envelope | 1,600 + 3,000 + 1,500 + 500 + 3,400 + 1,000 | **11,000** |
| Headroom against assignment limit | 25,000 - 11,000 | **14,000** |

The follow-up allowance is reserved inside the same overall THB 25,000 ceiling,
even if invoices fall in the next billing month; it is not a second monthly
budget. Confirm whether hosting can be stopped/prorated; if it requires another
full month, reprice follow-up before launch. Already-incurred or committed costs
remain counted after disabling requests.

| Four-week ticket sensitivity | Attempts cap | Total incl. fixed 5,000 + contingency 3,400 + follow-up 1,000 |
| --- | ---: | ---: |
| 1,000 (illustrative base) | 2,000 | THB 11,000 |
| 2,000 (higher pilot volume) | 4,000 | THB 12,600 |
| 4,800 (entire team's four-week volume stress case, not expected pilot traffic) | 9,600 | THB 17,080 |

At the base 1,000 tickets, doubling the attempt allowance to THB 1.60 gives
`9,400 + 1,000 x 2 x 1.60 = THB 12,600`; combining doubled allowance and 4,800
tickets gives THB 24,760, leaving only THB 240. Under that joint stress case,
do not launch without more headroom or lower bounded usage. These scenarios
are budget sensitivity, not evidence of actual provider cost or demand.

E3 reconciles daily usage with invoices/commitments; Product owns the budget
report; manager resolves trade-offs with the service lead. At projected total
spend >= THB 20,000 (80%), pause expansion and investigate volume/price/retry
drivers. Block further paid attempts when committed plus accrued costs and the
maximum next attempt would exceed THB 25,000 minus required closeout costs.
Reserve latency/in-flight exposure through request concurrency and per-request
caps; vendor alerts alone are not a hard cap. If these controls cannot be
implemented, no paid launch. Existing ticket handling remains manual.

## Logging and observability plan (R09)

**Current mock:** prints a result to stdout and input/config errors to stderr.
It writes no persistent logs and makes no network calls. Terminal redirection
can still create a file, so use only synthetic IDs and data. The following
telemetry is proposed for a future integrated pilot, not implemented here.

| Event/field | Purpose | Privacy/access boundary |
| --- | --- | --- |
| Pseudonymous ticket reference; category/cohort; event type; UTC timestamp | Relate arrival, draft/manual route, first substantive send, resolution, reopening | Controlled mapping stays in the existing ticket system; no names/emails/order numbers in telemetry |
| Outcome and reason; source ID/version; model/config/release version | Audit evidence selection and fallback; reproduce release behavior | No raw question, prompt, draft, or source-body text in operational logs |
| Latency, token/attempt counts, estimated charge and reconciled cost | Detect failures and forecast budget | Numeric metadata only; label estimated versus invoiced spend |
| Review/send actor reference, review action, edit flag | Verify every assisted send had human review | Restricted identity mapping and audit trail in ticket platform; never log credentials |

E3 maintains dashboards for draft/manual/error rates, latency, paid usage,
review coverage, and stale/missing measurement events. Product produces weekly
primary-metric summaries, counts, unresolved ages, and cohort comparisons; QA
inspects the random sample and all reported errors in the existing controlled
ticket system. The reason taxonomy separates normal manual handling from
technical failures. Metric event completeness is a launch gate; missing data
prevents an unsupported success claim.

## Privacy and review controls (R09)

For a real pilot, the client privacy/security owner must agree data categories,
access, processing destination, provider retention, and deletion arrangements
before any production data use. This is a proposed engineering process, not a
claim of legal compliance.

- Keep customer content in the existing service desk; minimize and redact input
  before any model call. Excluded sensitive/account-specific requests route to
  manual service. Redaction/detection must be evaluated; the mock does not do it.
- Use least-privilege service credentials without send/refund/order-write rights
  for the draft service. Store secrets outside code/logs; restrict egress to
  approved services; use authenticated encrypted connections.
- Allow only service lead/deputy to approve KB versions, with engineering review
  of publication/config changes. Approval fields in local fixtures do not provide
  this security. Reject conflicting/stale/unapproved evidence in production.
- Enforce human review on the service-desk send path; show source/version and
  require explicit review. An output boolean alone is not enforcement. Missing
  review evidence blocks assisted sends and triggers investigation.
- Proposed pilot telemetry retention: 30 days after final outcome review, then
  delete event-level data and mappings under client-approved policy; retain only
  approved non-identifying aggregate results. E3 executes deletion and records
  evidence; QA verifies. Existing ticket records follow the client's separate
  retention policy. Any incident hold needs a named owner, reason, and expiry.
- Restrict raw-content QA access to approved reviewers in the ticket system.
  Do not paste tickets or secrets into coding agents. This assignment uses only
  fictional data throughout.

## Pause, rollback, and recovery runbook (R09)

Target for a future integrated pilot: restore normal manual handling within
15 minutes of an acknowledged pause trigger during staffed service hours. This
is a proposed objective requiring a rehearsal, not a measured recovery time.
Schedule assisted operation only when E2/E3 and client review staff can respond;
otherwise default to manual. No unstaffed on-call coverage is assumed.

1. **Detect and own:** any review bypass, material exposure/unsupported claim,
   active unapproved policy, or exhausted spend boundary triggers a pause. Agent
   or QA alerts E2; E3 is backup; manager coordinates client communication.
2. **Stop drafting:** E2 disables the integrated drafting flag, blocks new model
   calls, drains/cancels queued attempts, and marks outstanding suggestions as
   unavailable. The ticket system continues normal manual service. No feature
   flag or queue exists in the local mock; these are integration requirements.
3. **Verify fallback:** E3 submits a known supported and unsupported synthetic
   ticket through the disabled integration and confirms both reach the manual
   queue with no draft/send. QA checks access/review audit and manager notifies
   the service lead of impact and next update within the same service hour.
4. **Contain and restore:** pin the last approved application/config/KB versions;
   discard stale suggestions without deleting tickets. Service lead reviews
   any affected sent responses; drafts cannot retract already-sent messages.
   For exposure, involve client security owner and restrict access immediately.
5. **Resume deliberately:** fix cause, run `make test` for this mock plus relevant
   integrated regression/privacy/disable checks, and rehearse fallback. E2/E3
   provide evidence; QA validates; service lead agrees restart on a small cohort
   with human review. A code rollback alone is not sufficient after data harm.

For the **current local submission**, rollback means stop invoking the CLI and
handle the ticket manually. It has no send endpoint, persistent state, or paid
requests to unwind. Restore a known approved local artifact/KB snapshot before
rerunning examples if a change is defective; no Git history or release tag is
claimed to exist. Future releases must record artifact hashes and approved
versions before launch.

## Handover and evidence mapping

Use `RELEASE_CHECKLIST.md` as the reusable launch/pause/handover template.
`CLIENT_UPDATE.md` contains the week-two auto-send response. All client actions,
quotes, service targets, staff allocations, and runtime controls above are
proposals; they have not occurred in a real pilot.

| Requirement | Written evidence |
| --- | --- |
| R04 | Capacity/effort totals; provider-neutral cost envelope and sensitivity |
| R09 | Current-versus-proposed logging, privacy, and rollback procedures |
| R11 | Four-week hours and owner/outcome matrix |
| R12 | Junior pairing plan, backups, and senior-absence coverage |
| R13 | Separate fictional client update |
| R14 | Separate reusable release/handover checklist and adoption instructions |

### Phase 4 verification record

The coding assistant ran `make check-estimates` successfully (exit 0) on
2026-11-30. The script recalculated the machine-readable assumptions in
`docs/planning/estimates.json`: 476 engineering hours, 604 contributor hours
within four weeks, 644 delivery-team hours including manager/follow-up, a THB
11,000 base envelope, and THB 14,000 base headroom. The THB 24,760 joint stress
case leaves THB 240 and is explicitly flagged for replanning before launch.
The written tables were reviewed against those outputs. This check verifies
arithmetic/capacity boundaries, not actual prices, staffing agreement, launch
readiness, or document completeness. Candidate personal verification remains
pending.
