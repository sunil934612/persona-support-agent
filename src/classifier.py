import os
from google import genai

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def classify_persona(user_message):

    prompt = f"""
Classify this customer into ONE category:

1. Technical Expert
2. Frustrated User
3. Business Executive

Message:
{user_message}

Return only category name.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text.strip()