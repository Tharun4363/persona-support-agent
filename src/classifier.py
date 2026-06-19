import os
import json

from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

# Create Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def classify_customer_persona(user_message: str) -> dict:

    system_instruction = """
You are a customer persona classification engine.

Classify the user into EXACTLY one persona:

1. Technical Expert
   - Uses APIs
   - Talks about logs
   - Mentions code
   - Uses technical terminology

2. Frustrated User
   - Emotional language
   - Complaints
   - Urgent requests
   - Angry tone

3. Business Executive
   - Focused on impact
   - Wants timelines
   - Wants concise information
   - Focuses on business outcomes

Return only JSON.
"""

    response_schema = {
        "type": "OBJECT",
        "properties": {
            "persona": {
                "type": "STRING",
                "enum": [
                    "Technical Expert",
                    "Frustrated User",
                    "Business Executive"
                ]
            },
            "confidence": {
                "type": "NUMBER"
            },
            "reasoning": {
                "type": "STRING"
            }
        },
        "required": [
            "persona",
            "confidence",
            "reasoning"
        ]
    }

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            response_mime_type="application/json",
            response_schema=response_schema,
            temperature=0.1
        )
    )

    return json.loads(response.text)


if __name__ == "__main__":

    test_message = (
        "Our API is returning 401 errors. "
        "Can you help debug the authentication flow?"
    )

    result = classify_customer_persona(test_message)

    print(json.dumps(result, indent=4))