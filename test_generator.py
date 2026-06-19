from src.rag_pipeline import LocalRAGPipeline
from src.generator import generate_adaptive_response

rag = LocalRAGPipeline()

results = rag.retrieve_context(
    "How do I reset my password?"
)

response = generate_adaptive_response(
    user_query="How do I reset my password?",
    persona="Frustrated User",
    context_chunks=results
)

print(response)