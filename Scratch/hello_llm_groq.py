
import os
from groq import Groq

# 1. Validate API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing")

# 2. Initialize Groq client
client = Groq(api_key=api_key)

# 3. Define messages
messages = [
    {
        "role": "system",
        "content": "You are a helpful Python tutor."
    },
    {
        "role": "user",
        "content": "Explain Python in 3 sentences."
    }
]

# 4. Call Groq model
MODEL = "openai/gpt-oss-120b"

response = client.chat.completions.create(
    model=MODEL,
    messages=messages
)

# 5. Extract response
answer = response.choices[0].message.content
finish_reason = response.choices[0].finish_reason

# 6. Extract token usage
usage = response.usage

input_tokens = usage.prompt_tokens
output_tokens = usage.completion_tokens
total_tokens = usage.total_tokens

# 7. Calculate estimated cost
INPUT_RATE = 0.15
OUTPUT_RATE = 0.60

input_cost = input_tokens / 1_000_000 * INPUT_RATE
output_cost = output_tokens / 1_000_000 * OUTPUT_RATE
total_cost = input_cost + output_cost

# 8. Print results
print("\n===== GROQ MODEL RESPONSE =====")
print(answer)

print("\n===== GENERATION DETAILS =====")
print("Model:", MODEL)
print("Finish Reason:", finish_reason)

print("\n===== TOKEN USAGE =====")
print("Input Tokens:", input_tokens)
print("Output Tokens:", output_tokens)
print("Total Tokens:", total_tokens)

print("\n===== ESTIMATED COST =====")
print(f"Input Cost:  ${input_cost:.6f}")
print(f"Output Cost: ${output_cost:.6f}")
print(f"Total Cost:  ${total_cost:.6f}")
