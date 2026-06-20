import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from src.classifier import classify_persona
from src.rag_pipeline import LocalRAG
from src.generator import generate_response
from src.escalator import (
    should_escalate,
    handoff_json
)


st.title(
    "Persona Adaptive Support Agent"
)

rag = LocalRAG()

query = st.text_area(
    "Enter customer query"
)

if st.button("Submit"):

    persona = classify_persona(query)

    chunks = rag.retrieve(query)

    st.write(
        f"Detected Persona: {persona}"
    )

    if should_escalate(
        query,
        chunks
    ):

        st.error(
            "Escalated To Human Agent"
        )

        st.json(
            handoff_json(
                query,
                persona,
                chunks
            )
        )

    else:

        answer = generate_response(
            query,
            persona,
            chunks
        )

        st.success(answer)