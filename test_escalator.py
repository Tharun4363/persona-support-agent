from src.rag_pipeline import LocalRAGPipeline
from src.escalator import (
    should_escalate,
    generate_handoff_summary
)

rag = LocalRAGPipeline()

results = rag.retrieve_context(
    "I want a refund immediately."
)

escalate = should_escalate(
    "I want a refund immediately.",
    results
)

print("Escalate:", escalate)

if escalate:

    summary = generate_handoff_summary(
        "Frustrated User",
        "I want a refund immediately.",
        results
    )

    print(summary)