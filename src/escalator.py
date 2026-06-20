def should_escalate(query, chunks):
    """
    Escalate only for:
    1. Billing/refund/payment/legal issues
    2. No relevant documents retrieved
    """

    sensitive_words = [
        "refund",
        "billing",
        "charge",
        "payment",
        "legal",
        "lawsuit",
        "duplicate charge",
        "account closure"
    ]

    query_lower = query.lower()

    # Sensitive issues
    if any(word in query_lower for word in sensitive_words):
        return True

    # No retrieved context
    if len(chunks) == 0:
        return True

    return False


def handoff_json(query, persona, chunks):
    return {
        "persona": persona,
        "issue": query,
        "sources": [c["source"] for c in chunks],
        "recommended_action": "Human agent review required."
    }