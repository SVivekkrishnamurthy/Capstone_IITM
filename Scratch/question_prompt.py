
import os
from groq import Groq

# ==================================================
# 1. INITIALIZE GROQ CLIENT
# ==================================================

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing")

client = Groq(api_key=api_key)

print("PASS: API key configured")
print("PASS: Groq client initialized")


# ==================================================
# 2. MODEL CONFIGURATION
# ==================================================

MODEL = "openai/gpt-oss-120b"


# ==================================================
# EXPERIMENT 1: SYSTEM PROMPT
# Same question, model and temperature
# Only system prompt changes
# ==================================================

print("\n" + "=" * 65)
print("EXPERIMENT 1: SYSTEM PROMPT")
print("=" * 65)

question = "Explain what an API is."

system_prompts = [
    "You are concise.",
    "You are a patient teacher. Use one everyday analogy and no jargon."
]

for system in system_prompts:

    messages = [
        {
            "role": "system",
            "content": system
        },
        {
            "role": "user",
            "content": question
        }
    ]

    response = client.chat.completions.create(
        model=MODEL,
        temperature=0,
        messages=messages
    )

    print(f"\n--- System: {system}")
    print(response.choices[0].message.content)


# ==================================================
# EXPERIMENT 2: TEMPERATURE
# Same question, model and system prompt
# Only temperature changes
# Two runs per temperature
# ==================================================

print("\n" + "=" * 65)
print("EXPERIMENT 2: TEMPERATURE")
print("=" * 65)

naming = [
    {
        "role": "system",
        "content": "You are concise."
    },
    {
        "role": "user",
        "content": (
            "Suggest one name for an assistant that answers "
            "questions about company documents. "
            "Reply with the name only."
        )
    }
]

for temperature in (0, 1.0):

    for run in (1, 2):

        response = client.chat.completions.create(
            model=MODEL,
            temperature=temperature,
            messages=naming
        )

        answer = response.choices[0].message.content

        print(
            f"Temperature {temperature:<3} | "
            f"Run {run}: {answer}"
        )


# ==================================================
# EXPERIMENT COMPLETED
# ==================================================

print("\n" + "=" * 65)
print("ALL EXPERIMENTS COMPLETED")
print("=" * 65)
