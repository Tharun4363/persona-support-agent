import json

SENSITIVE_KEYWORDS = [
    "refund",
    "billing",
    "duplicate charge",
    "legal",
    "lawsuit",
    "account deletion"
]


def should_escalate(user_query, context_chunks):

    query_lower = user_query.lower()

    for keyword in SENSITIVE_KEYWORDS:
        if keyword in query_lower:
            return True

    if len(context_chunks) == 0:
        return True

    return False


def generate_handoff_summary(
    persona,
    user_query,
    context_chunks
):

    handoff = {
        "persona": persona,
        "issue": user_query,
        "documents_used": list(
    set(
        chunk["source"]
        for chunk in context_chunks
    )
),
        "recommendation":
        "Review customer request and continue investigation."
    }

    return json.dumps(
        handoff,
        indent=4
    )