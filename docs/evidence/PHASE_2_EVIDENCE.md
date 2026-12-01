# Phase 2: runnable slice evidence

Recorded: 2026-11-30, Asia/Bangkok. All commands below were run by the coding
assistant from the project root using Python 3.14.0. Candidate personal review
and execution remain pending. These are smoke-run observations, not the Phase 3
automated test suite or final clean-environment verification.

## Implemented artifacts

- `src/pilot/workflow.py`: validated ticket/KB input, deterministic approved-question
  lookup, source-backed template draft, and manual fallback.
- `src/pilot/__main__.py`: JSON command-line input/output with explicit error exits.
- `examples/knowledge_base.json`: two fictional approved, versioned policies.
- `examples/tickets/`: delivery, returns, and unsupported order/refund examples.
- `Makefile`: dependency-free setup, single-ticket execution, and example demo.
- `README.md`: prerequisites, commands, output contract, scope, and limitations.

## Commands and observed outcomes

| Command | Exit | Observed result |
| --- | --- | --- |
| `make setup` | 0 | Created `.venv` without downloading packages. |
| `make demo` | 0 | Delivery and returns produced sourced drafts; unsupported order/refund ticket produced manual fallback. |
| `make run` | 0 | Default delivery ticket returned `draft_for_review`, source `KB-DELIVERY-001` version `1`, and `review_required=true`. |
| `make run TICKET=examples/tickets/returns.json` | 0 | Returned `draft_for_review`, source `KB-RETURNS-001` version `1`, and `review_required=true`. |
| `.venv/bin/python -m pilot --ticket examples/tickets/not-present.json` | 2 (expected) | JSON file-read error; no draft. |
| `.venv/bin/python -m pilot --ticket examples/knowledge_base.json` | 2 (expected) | JSON ticket-schema error; no draft. |

The unsupported example returned:

```json
{
  "ticket_id": "SYN-UNSUPPORTED-001",
  "status": "manual_handling",
  "reason": "no_supported_evidence",
  "suggested_reply": null,
  "source": null,
  "review_required": true,
  "model": "deterministic-mock-v1"
}
```

Delivery and returns replies used the selected policy text verbatim after a
fixed introductory sentence, with matching evidence excerpts. There is no send
operation, generative model, persistent log, or network integration.

## Limits and next checkpoint

Allowlist matching is a deliberately bounded mock. Unrecognized paraphrases
route manually. Approved configuration is trusted local fixture data, not
authenticated client approval. Unsupported language, conflicting evidence, and
unapproved evidence have routing branches, but broader branch verification is
not claimed by these smoke runs. The two required automated behavior checks
and recorded test results remain Phase 3 work. Final setup reproduction and
package review remain Phase 6 work.

R07 has runnable source and example-run evidence. R16 has fictional-only
fixtures at this checkpoint; final package review remains pending. R10 has an
initial disclosure of assistant implementation and verification, with no claim
of candidate personal verification.
