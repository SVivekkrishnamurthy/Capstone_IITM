
import os
from openai import OpenAI

# Step 1: Initialize the client
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("API key is missing")

client = OpenAI(api_key=api_key)

# Step 2: Define messages
messages = [
    {
        "role": "system",
        "content": "You are a helpful Python tutor. Explain concepts simply."
    },
    {
        "role": "user",
        "content": "What is Python? Explain in 3 sentences."
    }
]

# Step 3: Send request to the model
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages
)

# Step 4: Extract the answer
answer = response.choices[0].message.content

# Step 5: Print the answer
print("\nModel Response:")
print(answer)
