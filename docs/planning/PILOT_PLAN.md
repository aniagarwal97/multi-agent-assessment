# Phase 1: pilot scope, discovery, and decision plan

Status: Phase 1 planning complete; Phase 2 local mock implemented (see `PHASE_2_EVIDENCE.md`); Phase 3 automated checks passed (see `PHASE_3_EVIDENCE.md`). Client validation remains pending.

All organizations, policies, examples, and proposed thresholds below are fictional candidate assumptions. The supplied assignment provides the service baseline, team size, four-week duration, human-review requirement, and THB 25,000/month operating limit. It does not establish that these proposed choices have client approval or that results have been observed.

## Recommendation and domain

Run a four-week, human-reviewed drafting pilot for 10 customer-service agents at fictional **Mali Home**, a home-accessories retailer. Start with general policy questions answerable from an approved knowledge base. Use the pilot to determine whether faster responses are achievable without increasing repeat work.

The client customer-service lead owns policy approval and the decision to expand. Product owns scope and measurement definitions. The engineering manager owns technical readiness and recommends launch, pause, or continuation. QA owns the sampled quality review. These are proposed scenario responsibilities, not named appointments.

## Scope and exclusions (R02)

| Category | Eligible question | Required evidence |
| --- | --- | --- |
| Standard delivery policy | General delivery window or geographic coverage | Approved delivery-policy article |
| Standard return policy | General return window or process | Approved returns-policy article |

Proposed fictional policy content for Phase 2 fixtures: standard delivery takes 3-5 business days within the fictional service region; unused items can be returned within 14 calendar days of delivery through the support process. These are invented retailer rules, not statements about any real business or legal rights. Source IDs will be `KB-DELIVERY-001` and `KB-RETURNS-001`, each with a version and approval status. No refund entitlement or arrival guarantee should be inferred.

In scope:

- English-language, single-topic policy questions using fictional data in the submission.
- Approved, versioned policy evidence; an agent-visible source identifier and excerpt.
- Suggested replies requiring human review and send, or an explicit manual-handling outcome.
- A manual route for unknown, ambiguous, mixed-topic, unapproved, or unsupported requests.
- Measurement of all eligible assigned tickets, including those routed manually.

Excluded from the pilot proposal:

- Auto-send, autonomous actions, policy exceptions, order changes, refunds, and account access.
- Order-specific tracking, payments, identity checks, sensitive personal data, and high-risk advice.
- Multilingual support and additional categories until separately evaluated and approved.

Submission implementation boundaries: a local Python CLI, deterministic mock model, static fictional fixtures, no production integration, credentials, external model calls, UI, or deployment. English is a timebox assumption to validate with the client; it is not a claim about the client's actual language needs.

## First two days: discovery and decisions (R01)

These are activities proposed for the fictional pilot, not activities already completed.

| When | Validate with whom | Questions and evidence | Decision/output |
| --- | --- | --- | --- |
| Day 1 morning | Client service lead + Product | Which ticket categories cause delays? What fraction is general policy versus order-specific? What languages and channels are required? | Confirm eligible categories and exclusions; estimate volume from category-level records rather than agent headcount. |
| Day 1 morning | Service lead + QA | How are first response, business hours, resolution, and reopening currently counted? Does 15% refer to replies, tickets, or conversations, and over what window? | Agree metric dictionary; mark supplied baselines provisional until definitions match. |
| Day 1 afternoon | Knowledge-base owner + service lead | Are policies current, approved, non-conflicting, and suitable for customer replies? Who approves changes and how fast can errors be corrected? | Approve two versioned articles or reduce scope; name a backup approver. |
| Day 1 afternoon | Engineering manager + Product + QA | What access, data-retention, privacy, review, and incident constraints apply? Can eligible traffic and outcomes be measured without storing raw content? | Confirm human review, minimal event fields, launch blockers, and manual fallback. Detailed controls follow in Phase 4. |
| Day 2 morning | Product + QA + service lead | Can we recover four weeks of historical eligible-ticket metrics and identify ten suitable agents and comparable non-pilot agents? How do workload and shifts differ? | Establish category/shift baselines, comparison design, routing rule, and traffic forecast. |
| Day 2 afternoon | Engineering manager + team | What are dependencies, half-time Product/QA capacity, existing work, the junior's learning needs, and coverage for the senior's three-day absence? | Validate capacity assumptions and backup ownership before the Phase 4 allocation. |
| Day 2 afternoon | Client decision owner + Product | Are proposed targets, quality guardrails, budget inclusions, and a decision after seven-day follow-up acceptable? | Record a scope/metric agreement, outstanding blockers, and a launch/no-launch decision. No implied approval. |

If historical category-level data cannot be obtained, week 1 becomes an unassisted baseline/shadow period. Do not claim improvement against the team-wide eight-hour baseline without confirming comparability. If critical measurement, policy approval, or human-review controls remain unresolved, do not launch assisted drafting.

## Measurement design (R03)

### Population and comparison

Product tags eligible inbound tickets before drafting outcome is known. Include every eligible ticket assigned to the 10 pilot agents, including manual fallback, discarded drafts, and unassisted tickets during downtime. This avoids measuring only successful drafts.

Use the previous four weeks of comparable tickets to establish each cohort's baseline. During the pilot, compare pilot agents with eligible tickets handled by comparable agents among the remaining 25, matched or stratified by category, channel, language, shift, and priority. Their availability and match quality must be confirmed; they are not automatically a valid control group. Keep routing stable and log deviations. Do not divert easy tickets into the pilot.

If routing permits, prefer random assignment of eligible incoming tickets across available pilot and comparison agents within those strata, balanced for capacity. Otherwise report the comparison as observational and disclose residual agent/selection differences. Product owns the analysis; QA checks definitions and samples.

Proposed business clock: Monday-Friday 09:00-18:00 Asia/Bangkok, excluding client-agreed holidays. This must be replaced if the client's service hours differ. Count only open service time between ticket arrival and first substantive, human-sent response; exclude automated acknowledgements. Report tickets still awaiting response separately with their current waiting age; do not silently drop them from a favorable median.

### Exactly two primary success criteria

| Criterion | Definition and baseline plan | Proposed pass rule |
| --- | --- | --- |
| Faster first substantive response | Median business-hour time from arrival to first human-sent substantive reply for all eligible pilot tickets. The supplied eight hours is provisional; measure the eligible pilot cohort baseline Bp and matched comparison baseline Bc using the same clock. | Pilot median Pp <= 0.75 x Bp, and improvement >= 15 percentage points greater than the comparison cohort's relative improvement. If Bp is eight hours, the first threshold is six hours. |
| Reopening stays within an agreed tolerance | Percentage of resolved eligible ticket conversations reopened for the same issue within seven calendar days of first resolution; count a ticket once. The supplied 15% of replies may use a different denominator: remeasure both cohorts under this ticket-level definition. | Pilot matured reopening rate <= its remeasured baseline + 2 percentage points AND <= the concurrent matched comparison rate + 2 percentage points. If the confirmed baseline is 15%, the baseline-based cap is 17%. This is an operational tolerance, not statistical proof of equivalence. |

For response-time comparison, define pilot improvement as `1 - Pp/Bp`, comparison improvement as `1 - Pc/Bc`, and require their difference to be at least `0.15`. Example only: baseline eight hours for both; pilot six hours and comparison 7.6 hours yield 25% versus 5%, a 20-point improvement difference. Positive, comparable baselines are required. Report strata and ticket counts alongside the combined summary; disclose changes in category mix.

For reopening, use a fixed seven-day follow-up per resolved ticket. An unresolved ticket is not a success: report unresolved counts/age separately. If unresolved share grows more than five percentage points against the matched baseline or comparison, hold expansion and investigate even if primary metrics pass. This prevents better-looking reopening rates from delayed resolutions.

### Volume, maturity, and review cadence

- Week 1: validate historical baselines, operate shadow/baseline if needed, train agents, and verify readiness. No assisted launch before readiness is met.
- Weeks 2-4: run the bounded assisted pilot with weekly category-level reports; inspect safety events daily.
- Proposed minimum decision sample: 200 eligible first-response observations per cohort and 200 resolved tickets with complete seven-day reopening follow-up per cohort. These are pragmatic minimums, not a power calculation or guarantee of precision. If volume cannot support them, reduce claims and defer expansion.
- Stop enrolling pilot tickets at the end of week 4. Each reopening observation needs seven calendar days after resolution to mature. The earliest final review is seven days after enrollment ends; late-resolved/unresolved cases may still be immature then and must be disclosed. Hold expansion if those cases materially affect the conclusion. A week-4 report is provisional; follow-up analysis is not a fifth week of assisted operation. The operating plan reserves follow-up effort and costs; additional cycles require a separate decision.
- Report counts, missing data, unresolved tickets, and uncertainty. Use a suitable interval for reopening proportions and describe response-time variability when analyzing actual results. If uncertainty could materially change the decision, gather more evidence through a separately approved extension rather than declaring success.

## Expansion, hold, and stop rules (R05)

All thresholds are proposed for day-two agreement. No real pilot results exist.

| Decision | Trigger | Owner/action |
| --- | --- | --- |
| Launch | Approved evidence, human review enforced, fallback verified, baseline/measurement plan accepted, trained agents, and cost/capacity envelope agreed | Engineering manager recommends; service lead authorizes bounded pilot. |
| Expand gradually | Both primary criteria pass on sufficient, mature and comparable data; no material unresolved safety issue; reviewed factual quality and support ownership acceptable; forecast operating cost <= THB 25,000/month | Service lead approves one additional bounded cohort, retaining human review and staged rollback. Passing criteria permits consideration, not automatic expansion to all 35 agents. |
| Hold / propose extension | Insufficient samples, immature follow-up, missing or incomparable measurements, inconclusive uncertainty, unresolved workload imbalance, or only one primary criterion passes | Keep default manual service; propose a bounded evidence-gathering plan with a separate capacity/budget decision. No automatic extension beyond four weeks. |
| Stop for lack of value | At the final review, response target misses despite adequate evidence, reopening exceeds either tolerance, or sustainable operation cannot fit the budget/capacity | Service lead ends assisted pilot; engineering manager returns eligible work to normal manual handling and records lessons. |
| Immediately pause assisted drafting | Any human-review bypass, material data exposure, or material unsupported customer claim; unapproved/conflicting policy in active use | Engineering manager disables drafting, preserves minimal incident evidence, and notifies service lead. Resume only after correction, targeted recheck, and explicit service-lead agreement. |

Safety pause takes precedence at any time. A hold applies to an interim or inconclusive result; a conclusive final miss on sufficient mature evidence follows the stop rule, including when only one primary criterion passes.

Suggested supporting safeguards: QA reviews 20 randomly selected assisted drafts each week, plus all reported errors, tracking unsupported claims and material edits. This small sample is an early warning, not evidence that errors never occur. Track usage/acceptance and fallback rate to explain value, not as substitutes for the two primary outcomes. Alert at 80% of the agreed operating budget forecast; pause expansion and revise the plan if forecast exceeds the cap. `OPERATIONS_PLAN.md` provides the Phase 4 cost and release/rollback plans; runtime controls are proposed integration requirements, not implemented in the mock.

The auto-send request is a change in the approved risk boundary. Retain human review during this pilot. Assess rationale and evidence separately; `CLIENT_UPDATE.md` provides the Phase 4 response and options. Senior absence does not reduce review requirements.

## Technical risk and runnable-slice contract

Risk to validate: **the workflow might produce a plausible reply when approved evidence is missing.** The narrow experiment will check that a recognized supported policy question yields only a source-backed, review-required draft, while an unsupported question yields a manual outcome without an invented answer.

Phase 2 contract (now implemented using exact normalized question allowlists):

- Input: synthetic ticket identifier and English question; static approved KB entries with ID, version, approval status, and policy text.
- Lookup: deterministic, bounded matching of the two supported intents. Unknown or ambiguous evidence takes the manual route. Ticket text cannot approve evidence or trigger actions.
- Supported output: `status=draft_for_review`, suggested reply, source ID/version and evidence excerpt, `review_required=true`. No sending capability.
- Unsupported output: `status=manual_handling`, reason, no suggested reply and no claimed source.
- Fixtures: a supported delivery-policy question, a supported returns-policy question, and an unsupported order/refund question, all fictional. Tests in Phase 3 cover supported evidence and unsupported fallback.

The mock can validate the branch contract and evidence plumbing on these fixtures. It cannot establish real retrieval accuracy, resistance to adversarial phrasing, generative factuality, privacy compliance, production performance, or actual service improvement. A production model would require a broader representative evaluation and integration controls before use; the six-hour submission will disclose this rather than imply validation.

## Phase 1 completion evidence

| Requirement | Evidence in this document | Status |
| --- | --- | --- |
| R01 | First-two-day discovery table and launch blockers | Written; client validation pending |
| R02 | Scope/exclusion table and implementation boundaries | Written |
| R03 | Two primary criteria, baseline definitions, comparison and follow-up plan | Written; proposed targets |
| R05 | Launch/expand/hold/stop/pause decision table | Written; client agreement pending |

Planning assumptions A01-A03 remain explicitly conditional on traffic, definitions, and client agreement. A06-A07 are resolved as submission design choices above. This is planning evidence for later PDF pages 1-3, not a generated PDF or proof of pilot results. Phase 2 defines the fictional service region as Mali City; this elaborates the example policy without claiming real geographic coverage.
