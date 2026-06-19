import os

import streamlit as st

from src.classifier import classify_customer_persona
from src.rag_pipeline import LocalRAGPipeline
from src.generator import generate_adaptive_response
from src.escalator import (
    should_escalate,
    generate_handoff_summary
)

st.set_page_config(
    page_title="Persona Support Agent",
    page_icon="🤖"
)

st.title("🤖 Persona-Adaptive Customer Support Agent")

# Initialize RAG
rag = LocalRAGPipeline()

# Load all documents once
if "documents_loaded" not in st.session_state:

    for file in os.listdir("data"):

        path = os.path.join("data", file)

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            rag.ingest_document(
                file,
                f.read()
            )

    st.session_state.documents_loaded = True

user_query = st.text_area(
    "Enter customer message:"
)

if st.button("Submit"):

    if user_query.strip():

        try:
            persona_result = classify_customer_persona(
                user_query
            )
        except Exception as e:
            st.error(
                f"Gemini API Error: {str(e)}"
            )
            st.stop()

        persona = persona_result["persona"]

        context_chunks = rag.retrieve_context(
            user_query
        )

        escalation = should_escalate(
            user_query,
            context_chunks
        )

        st.subheader("Detected Persona")
        st.write(persona)
        st.subheader("Confidence Score")
        st.write(f"{persona_result['confidence']:.2f}")

        st.subheader("Retrieved Sources")

        sources = list(
            set(
                chunk["source"]
                for chunk in context_chunks
            )
        )

        st.write(sources)

        if escalation:

            st.error(
                "Escalation Required"
            )

            summary = generate_handoff_summary(
                persona,
                user_query,
                context_chunks
            )

            st.subheader(
                "Human Handoff Summary"
            )

            st.code(
                summary,
                language="json"
            )

        else:

            response = generate_adaptive_response(
                user_query,
                persona,
                context_chunks
            )

            st.subheader(
                "Generated Response"
            )

            st.write(response)