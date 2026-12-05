
import os
from groq import Groq

# --------------------------------------------------
# 1. Configuration
# --------------------------------------------------

MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """
You are a helpful AI assistant.
Answer accurately and clearly.
If you are uncertain, acknowledge it.
"""

TEMPERATURE = 0

# --------------------------------------------------
# 2. Initialize Groq Client
# --------------------------------------------------

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing")

client = Groq(api_key=api_key)


# --------------------------------------------------
# 3. Reusable API Call Function
# --------------------------------------------------

def call(question: str):

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question cannot be empty")

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": question
        }
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=TEMPERATURE,
        max_completion_tokens=1000
    )

    return response


# --------------------------------------------------
# 4. Reusable Answer Function
# --------------------------------------------------

def ask(question: str) -> str:

    response = call(question)

    return response.choices[0].message.content or ""
