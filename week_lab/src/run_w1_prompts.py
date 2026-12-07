
import re
import sys
from pathlib import Path
from datetime import datetime, timezone

# ==================================================
# STEP 0: PROJECT CONFIGURATION
# ==================================================

RUN_CAPSTONE = True

# Find repository root (location of this script)
ROOT = Path(__file__).resolve().parents[1]

# Add repository root to Python path
sys.path.insert(0, str(ROOT))

# Output directory
RUNS_DIR = ROOT / "docs" / "runs"
RUNS_DIR.mkdir(parents=True, exist_ok=True)


# ==================================================
# STEP 1: TEST REUSABLE MODULE
# ==================================================

if RUN_CAPSTONE:

    from src.hello_llm import (
    ask,
    call,
    MODEL as CAP_MODEL,
    SYSTEM_PROMPT
)

    print("=" * 65)
    print("STEP 1: TEST REUSABLE MODULE")
    print("=" * 65)

    print(
        "Model:", CAP_MODEL,
        "· System Prompt:", repr(SYSTEM_PROMPT)
    )

    # Test the reusable ask() function
    print("\nTest Response:")

    answer = ask("Say hello in one sentence.")

    print(answer)

    print("\nPASS: Reusable module working")


    # ==================================================
    # STEP 2: PREPARE THREE QUESTIONS
    # ==================================================

    print("\n" + "=" * 65)
    print("STEP 2: PREPARE THREE QUESTIONS")
    print("=" * 65)

    QUESTIONS = [
        "What is Retrieval-Augmented Generation (RAG)?",
        "Why might an LLM hallucinate when answering questions?",
        "How do vector databases help retrieve relevant documents?"
    ]

    for i, question in enumerate(QUESTIONS, 1):
        print(f"{i}. {question}")


    # ==================================================
    # STEP 3: EXECUTE AND SAVE THREE RUNS
    # ==================================================

    print("\n" + "=" * 65)
    print("STEP 3: EXECUTE AND SAVE THREE RUNS")
    print("=" * 65)

    # Create output directory
    RUNS_DIR.mkdir(parents=True, exist_ok=True)

    for i, q in enumerate(QUESTIONS, 1):

        print(f"\nProcessing Run {i:02d}")
        print("Question:", q)

        # Get complete model response
        r = call(q)

        # Generate filename
        slug = "-".join(
            re.findall(r"[a-z0-9]+", q.lower())[:4]
        ) or "question"

        path = RUNS_DIR / f"{i:02d}-{slug}.md"

        # Extract answer
        answer = r.choices[0].message.content or ""

        # Extract metadata
        timestamp = datetime.now(timezone.utc)

        prompt_tokens = r.usage.prompt_tokens
        completion_tokens = r.usage.completion_tokens

        finish_reason = r.choices[0].finish_reason

        # Save Markdown file
        content = (
            f"# Run {i:02d}\n\n"
            f"- **When:** {timestamp:%Y-%m-%d %H:%M} UTC\n"
            f"- **Model:** {r.model} · temperature 0\n"
            f"- **System prompt:** {SYSTEM_PROMPT}\n"
            f"- **Tokens:** {prompt_tokens} in / "
            f"{completion_tokens} out "
            f"· finish: {finish_reason}\n\n"
            f"## Question\n\n{q}\n\n"
            f"## Answer\n\n{answer}\n"
        )

        path.write_text(content, encoding="utf-8")

        print("Answer:", answer)
        print("Input Tokens:", prompt_tokens)
        print("Output Tokens:", completion_tokens)
        print("Finish Reason:", finish_reason)
        print("Saved:", path)


    # ==================================================
    # FINAL STATUS
    # ==================================================

    print("\n" + "=" * 65)
    print("CAPSTONE EXECUTION COMPLETED")
    print("=" * 65)

    print("Model:", CAP_MODEL)
    print("Total Questions:", len(QUESTIONS))
    print("Saved Files:", RUNS_DIR)

else:
    print("RUN_CAPSTONE is False. Execution skipped.")
