import os
from google import genai

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_response(
    query,
    persona,
    chunks
):

    context = "\n".join(
        [c["text"] for c in chunks]
    )

    if persona == "Technical Expert":

        style = """
Provide technical explanation,
API details,
and troubleshooting steps.
"""

    elif persona == "Frustrated User":

        style = """
Be empathetic.
Use bullet points.
Keep language simple.
"""

    else:

        style = """
Focus on business impact.
Keep answer concise.
Mention timelines.
"""

    prompt = f"""
{style}

Answer ONLY using context.

Context:
{context}

Question:
{query}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text