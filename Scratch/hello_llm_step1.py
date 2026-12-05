import sys
import os
from openai import OpenAI

print("Python Version:", sys.version)
print("Python Executable:", sys.executable)

print("Starting pre-flight validation...")

# 1. Verify Python
print("\n1. Python Validation")

if sys.version_info >= (3, 9):
    print("PASS: Python version:", sys.version.split()[0])
else:
    raise RuntimeError("FAIL: Python 3.9 or higher required")

# 2. Verify API Key
print("\n2. API Key Validation")

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("FAIL: API key is missing")

print("PASS: API key is configured")

# 3. Verify Client
print("\n3. Client Validation")

client = OpenAI(api_key=api_key)

print("PASS: OpenAI client initialized")

# Final Result
print("\nAll pre-flight checks passed!")
print("Ready to make an LLM request.")

# No model call is performed.

