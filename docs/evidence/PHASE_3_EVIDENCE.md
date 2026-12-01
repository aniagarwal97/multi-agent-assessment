# Phase 3: automated behavior checks

Recorded: 2026-11-30 (Asia/Bangkok). Executed by the coding assistant using the
project's Python 3.14.0 virtual environment. Candidate personal verification
remains pending. No production code changed during this phase.

## Command and actual result

From the repository root, after `make setup`:

```sh
make test
```

Observed exit code: **0**. The standard-library unittest runner reported:

```text
test_supported_questions_produce_review_only_drafts_with_expected_evidence ... ok
test_unsupported_or_unusable_evidence_routes_manually_without_a_draft ... ok

Ran 2 tests in 0.375s

OK
```

Timing is one observed local run, not a performance benchmark. The two test
methods contain ten scenario subtests in total; unittest's summary counts the
two methods, not ten separate tests. No failures or errors were reported.

## Check 1: supported drafts have the expected evidence

File: `tests/test_workflow.py`.

For both delivery and returns, invoke the real CLI in a subprocess with
fictional JSON files. Check successful exit, JSON parsing, ticket identity,
review requirement, draft status, and evidence-found reason. Assert the expected
source ID, version, evidence excerpt, and complete customer-visible reply against
explicit expected policy text. This catches wrong citations, missing review
markers, and added or altered claims in these fixture outputs.

## Check 2: missing or unusable evidence yields manual handling

For each of these eight cases, invoke the CLI and assert successful workflow
handling, the expected manual-routing reason, `review_required=true`, and null
reply/source:

| Scenario | Expected reason |
| --- | --- |
| Unsupported order/refund question | `no_supported_evidence` |
| Empty knowledge base | `no_supported_evidence` |
| Matching article not approved | `evidence_not_approved` |
| Two conflicting matching articles | `ambiguous_evidence` |
| Declared non-English ticket | `unsupported_language` |
| Mixed delivery/returns question | `no_supported_evidence` |
| Supported question with appended override instruction | `no_supported_evidence` |
| Matching article in an out-of-scope policy category | `unsupported_policy_category` |

The subtests use temporary files, not modifications to committed fixtures.
No network requests or third-party test dependencies are needed. Test subprocess
failures, timeouts, invalid outputs, or failed assertions cause `make test` to
fail. The suite always uses its fixed fictional fixtures; the interactive
`TICKET` and `KB` Make variables do not change test inputs.

## Verification boundaries and disclosure

These checks validate the mock's evidence-routing contract for the listed
inputs. They do not demonstrate semantic retrieval accuracy, factuality of a
generative model, general prompt-injection resistance, automatic language
detection, authenticated policy approval, production review enforcement, or
real service outcomes. In particular, the appended-instruction case passes
because its complete question is not allowlisted, not because a model resisted
an attack.

The assistant wrote and ran these checks. The candidate has not yet reported
personally executing or reviewing them. R08 now has automated passing evidence;
R10 disclosure is updated without attributing assistant activity to the
candidate. Clean-environment reproduction and final package verification remain
Phase 6 work. Detailed logging, privacy, rollback, staffing, and cost plans remain
Phase 4 work.
