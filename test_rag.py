from src.rag_pipeline import LocalRAGPipeline

rag = LocalRAGPipeline()

with open(
    "data/password_reset_guide.txt",
    "r",
    encoding="utf-8"
) as f:

    rag.ingest_document(
        "password_reset_guide",
        f.read()
    )

results = rag.retrieve_context(
    "How do I reset my password?"
)

print(results)