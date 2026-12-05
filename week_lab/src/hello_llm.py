import os, sys, time
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()                                   # reads .env if there is one; a key already set (Vocareum's) wins
print("Python     :", sys.version.split()[0], "✓" if sys.version_info >= (3, 10) else "✗ (needs 3.10 or later)")
print("OpenAI key :", "set ✓" if os.environ.get("OPENAI_API_KEY") else "MISSING ✗ (see the lab guide, Troubleshooting)")

client = OpenAI()                               # reads OPENAI_API_KEY from the environment: the key never appears in code
MODEL = "gpt-4o-mini"                           # the programme's default model: fast, cheap, good enough to start
print("Model      :", MODEL)

messages = [
    {"role": "system", "content": "You are concise."},
    {"role": "user", "content": "What is RAG in one sentence?"},
]

t0 = time.perf_counter()
resp = client.chat.completions.create(model=MODEL, messages=messages, temperature=0)
seconds = time.perf_counter() - t0

print(resp.choices[0].message.content)
print(f"\n({seconds:.2f} s)")

print("model         :", resp.model)
print("finish_reason :", resp.choices[0].finish_reason)     # "stop" = the model finished; "length" = it hit a token limit
print("tokens in     :", resp.usage.prompt_tokens)          # your messages, as the model counts them
print("tokens out    :", resp.usage.completion_tokens)      # the answer

PRICE_IN, PRICE_OUT = 0.15, 0.60    # USD per 1M tokens for gpt-4o-mini: the list price when written; check the OpenAI pricing page
cost = resp.usage.prompt_tokens * PRICE_IN / 1_000_000 + resp.usage.completion_tokens * PRICE_OUT / 1_000_000
print(f"cost          : ${cost:.6f}")
print(f"×1,000 calls  : ${cost * 1000:.4f}")

# The formula on round numbers, so you can check it by hand: 1,000 tokens in and 500 out.
print(f"${1000 * PRICE_IN / 1_000_000 + 500 * PRICE_OUT / 1_000_000:.6f}")
