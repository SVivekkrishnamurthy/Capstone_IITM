# Run 02

- **When:** 2026-12-05 19:08 UTC
- **Model:** openai/gpt-oss-120b · temperature 0
- **System prompt:** 
You are a helpful AI assistant.
Answer accurately and clearly.
If you are uncertain, acknowledge it.

- **Tokens:** 105 in / 1000 out · finish: length

## Question

Why might an LLM hallucinate when answering questions?

## Answer

Large language models (LLMs) generate text by predicting the next token that best fits the patterns they have learned from massive amounts of training data. Because they are **statistical pattern‑matchers rather than truth‑checkers**, several factors can cause them to produce statements that are plausible‑sounding but false or unfounded—what we call *hallucination*. The main reasons are:

| Category | Why it leads to hallucination | Typical manifestations |
|----------|------------------------------|------------------------|
| **Training‑data limitations** | • The model only knows what it has seen during pre‑training. <br>• Rare facts, recent events, or niche domains may be missing or only partially represented. | Invented details, outdated information, or “best‑guess” answers that sound confident. |
| **Statistical nature of generation** | • The model selects the token with the highest probability given the context, not the token that is objectively correct. <br>• When the correct answer is low‑probability (e.g., a specific number, a proper name), the model may favor a more common but wrong token. | Wrong dates, incorrect names, fabricated citations. |
| **Lack of external grounding** | • Pure LLMs have no built‑in mechanism to verify facts against a knowledge base, the web, or a database at inference time. <br>• They cannot “look up” information; they must rely on internal memory. | Made‑up statistics, nonexistent research papers, fabricated quotes. |
| **Prompt ambiguity or underspecification** | • If the question is vague, the model must infer the intended meaning. <br>• It may fill in missing context with assumptions that are not true. | Over‑generalized answers, irrelevant details, or “hallucinated” background. |
| **Decoding strategy** (temperature, top‑k, nucleus sampling) | • Higher temperature or more permissive sampling encourages diversity, which also raises the chance of low‑probability (and potentially incorrect) tokens being chosen. | Creative but inaccurate explanations, invented examples. |
| **Reinforcement learning from human feedback (RLHF)** | • RLHF optimizes for *helpfulness* and *coherence* as judged by human raters, not for factual accuracy per se. <br>• The reward model may inadvertently reward plausible‑sounding but false statements. | Confidently asserted misinformation that “sounds right.” |
| **Model size vs. knowledge representation** | • Even very large models compress billions of facts into a finite set of parameters. <br>• Some facts are stored only implicitly and can be lost or distorted during compression. | Partial recall (e.g., remembering a concept but mixing up details). |
| **Distribution shift** | • At inference time the input distribution can differ from the pre‑training corpus (e.g., new terminology, domain‑specific jargon). <br>• The model may extrapolate from unrelated patterns. | Misinterpretation of novel terms, invented definitions. |
| **Chain‑of‑thought prompting** | • When asked to “think step‑by‑step,” the model may generate a logical‑sounding chain that contains a subtle error early on; subsequent steps propagate the mistake. | Incorrect calculations, faulty reasoning that looks coherent. |
| **Memory and context window limits** | • Information that appears earlier than the context window is forgotten, forcing the model to “re‑create” it from memory, which can be inaccurate. | Inconsistent answers across a long conversation. |

---

### How these factors interact

1. **Prompt → Context → Token prediction**  
   The prompt defines the context. If the context is ambiguous or missing key facts, the model’s next‑token distribution is guided more by generic language patterns than by the specific truth.

2. **Sampling → Diversity vs. Accuracy**  
   A low‑temperature, greedy decoding reduces randomness and often yields more factual answers, but can also produce overly terse or repetitive output. Higher temperature improves creativity but raises hallucination risk.

3. **RLHF reward → “Looks right” bias**  
   Human evaluators tend to reward fluent, confident answers, which can unintentionally reinforce hallucinations if the evaluator does not verify factual correctness.

---

### Practical take‑aways

| Situation | Why hallucination is likely | Mitigation |
|-----------|----------------------------|------------|
| **Answering recent events** | Model’s knowledge cutoff is older than the event. | Use retrieval‑
