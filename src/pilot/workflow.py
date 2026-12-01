"""Deterministic mock: approved question lookup, then verbatim policy drafting.

The allowlist is deliberately small. This is workflow validation, not semantic
retrieval or a production language model.
"""

import re


class InputError(ValueError):
    """Invalid ticket or knowledge-base configuration."""


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def normalize(question):
    """Ignore case, repeated spaces, and trailing sentence punctuation only."""
    return re.sub(r"\s+", " ", question.strip().casefold()).rstrip(".?!")


def validate_ticket(ticket):
    if not isinstance(ticket, dict) or not all(
        _text(ticket.get(key)) for key in ("id", "question", "language")
    ):
        raise InputError("Ticket must contain nonempty id, question, and language strings.")


def validate_kb(kb):
    if not isinstance(kb, dict) or not isinstance(kb.get("articles"), list):
        raise InputError("Knowledge base must contain an articles list.")
    seen_ids = set()
    for article in kb["articles"]:
        if not isinstance(article, dict) or not all(
            _text(article.get(key))
            for key in ("id", "version", "intent", "text", "approved_by")
        ):
            raise InputError("Each article requires id, version, intent, text, and approved_by strings.")
        if article["id"] in seen_ids:
            raise InputError("Knowledge base contains a duplicate article ID.")
        seen_ids.add(article["id"])
        if type(article.get("approved")) is not bool:
            raise InputError("Article approved must be a boolean.")
        questions = article.get("supported_questions")
        if not isinstance(questions, list) or not questions or not all(
            _text(question) for question in questions
        ):
            raise InputError("Each article requires a nonempty supported_questions list.")


def draft_reply(ticket, kb):
    """Return a review-only draft with evidence, or a manual-handling outcome."""
    validate_ticket(ticket)
    validate_kb(kb)
    result = {
        "ticket_id": ticket["id"],
        "status": "manual_handling",
        "reason": None,
        "suggested_reply": None,
        "source": None,
        "review_required": True,
        "model": "deterministic-mock-v1",
    }
    if ticket["language"] != "en":
        result["reason"] = "unsupported_language"
        return result

    question = normalize(ticket["question"])
    candidates = [
        article
        for article in kb["articles"]
        if question in {normalize(q) for q in article["supported_questions"]}
    ]
    if not candidates:
        result["reason"] = "no_supported_evidence"
        return result
    # Even one unapproved conflicting candidate prevents selection of evidence.
    if len(candidates) != 1:
        result["reason"] = "ambiguous_evidence"
        return result
    article = candidates[0]
    if not article["approved"]:
        result["reason"] = "evidence_not_approved"
        return result
    if article["intent"] not in {"delivery_policy", "returns_policy"}:
        result["reason"] = "unsupported_policy_category"
        return result

    result.update(
        status="draft_for_review",
        reason="approved_evidence_found",
        suggested_reply=f"According to Mali Home's approved policy: {article['text']}",
        source={
            "id": article["id"],
            "version": article["version"],
            "excerpt": article["text"],
        },
    )
    return result
