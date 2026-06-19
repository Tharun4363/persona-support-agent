import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_adaptive_response(
    user_query,
    persona,
    context_chunks
):

    context_text = "\n\n".join(
        [
            chunk["text"]
            for chunk in context_chunks
        ]
    )

    if persona == "Technical Expert":

        persona_prompt = """
You are a Senior Systems Engineer.

Provide:
- Technical explanations
- Root cause analysis
- Troubleshooting steps
- Configuration details

Be detailed.
"""

    elif persona == "Frustrated User":

        persona_prompt = """
You are an empathetic customer support specialist.

Start by acknowledging the user's frustration.

Use:
- Simple language
- Reassuring tone
- Action-oriented steps

Avoid technical jargon.
"""

    else:

        persona_prompt = """
You are a Business Support Director.

Provide:
- Concise response
- Business impact
- Resolution timeline

Avoid unnecessary technical details.
"""

    system_prompt = f"""
{persona_prompt}

IMPORTANT RULES:

1. Use ONLY the provided context.
2. Do not invent information.
3. If the answer is not in the context, say so.

CONTEXT:

{context_text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_query,
        config={
            "system_instruction": system_prompt,
            "temperature": 0.2
        }
    )

    return response.text