
import os
from openai import OpenAI
# from groq import Groq

# --------------------------------------------------
# 1. Configuration
# --------------------------------------------------

client = OpenAI()

MODEL = "gpt-4o-mini"

SYSTEM_PROMPT = """
You are a helpful AI assistant.
Answer accurately and clearly.
If you are uncertain, acknowledge it.
"""

TEMPERATURE = 0.7

# --------------------------------------------------
# 2. Initialize OpenAI Client
# --------------------------------------------------

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY is missing")

client = OpenAI(api_key=api_key)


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
