# Run 01

- **When:** 2026-12-05 19:08 UTC
- **Model:** openai/gpt-oss-120b · temperature 0
- **System prompt:** 
You are a helpful AI assistant.
Answer accurately and clearly.
If you are uncertain, acknowledge it.

- **Tokens:** 104 in / 1000 out · finish: length

## Question

What is Retrieval-Augmented Generation (RAG)?

## Answer

**Retrieval‑Augmented Generation (RAG)** is a hybrid AI architecture that combines two distinct capabilities:

| Component | What it does | Typical model |
|-----------|--------------|---------------|
| **Retriever** | Searches an external knowledge source (documents, database, web index, etc.) for pieces of text that are relevant to the current user query. | Dense vector retrievers (e.g., FAISS + DPR, ColBERT, Sentence‑Transformers), sparse retrievers (BM25, Elasticsearch), or hybrid combos. |
| **Generator** | Takes the retrieved passages (often concatenated with the original prompt) and produces a fluent, context‑aware answer. | Large language models (LLMs) such as GPT‑3/4, LLaMA, T5, PaLM, etc. |

The overall workflow looks like this:

1. **User query** → (optional preprocessing, query expansion).  
2. **Retriever** searches a large external corpus and returns *k* most relevant chunks (e.g., 5–20 passages).  
3. The retrieved chunks are **combined with the original query** (often with a short instruction) to form a *prompt* for the generator.  
4. **Generator** produces the final answer, grounding it in the retrieved evidence.  
5. (Optional) **Post‑processing**: citation insertion, answer verification, or re‑ranking of retrieved passages.

---

## Why RAG?

| Problem with pure LLMs | How RAG helps |
|------------------------|----------------|
| **Knowledge cut‑off** – LLMs only know what they saw during pre‑training (e.g., up to 2023). | The retriever can pull up‑to‑date documents from a live index. |
| **Hallucinations** – LLMs may fabricate facts. | The generator can be forced to cite concrete passages, reducing hallucination. |
| **Parameter inefficiency** – Adding new facts requires re‑training or fine‑tuning a massive model. | Updating the external corpus is cheap; no model retraining needed. |
| **Explainability** – Pure generation gives no trace of where information came from. | Retrieved passages can be shown as evidence, improving transparency. |

---

## Core Design Choices

| Design Aspect | Options | Trade‑offs |
|---------------|---------|------------|
| **Retriever type** | • Sparse (BM25) – fast, exact term matching.<br>• Dense (bi‑encoder) – semantic similarity, better recall for paraphrases.<br>• Hybrid (combine scores). | Sparse is cheap and interpretable; dense needs vector indexes and training data but handles synonyms. |
| **Corpus** | • Static dump (Wikipedia, scientific papers).<br>• Dynamic web crawl or internal knowledge base.<br>• Structured DB (SQL, graph) converted to text. | Larger corpora improve coverage but increase latency and storage. |
| **Number of passages (k)** | 1–5 for concise answers; 10–20 for thorough, multi‑step reasoning. | More passages give richer context but raise token cost and risk of “information overload”. |
| **Prompt format** | • Simple concatenation (`Q: …\nPassage1\nPassage2…`).<br>• Structured (e.g., `Context: …\nQuestion: …`).<br>• Instruction‑tuned templates (`Answer using only the above context`). | Structured prompts guide the model to stay grounded; simple concatenation is easier but may lead to drift. |
| **Generator size** | Small (e.g., 7B) vs. large (e.g., 70B) LLMs. | Larger models produce higher‑quality prose but cost more compute; smaller models rely more heavily on high‑quality retrieval. |
| **Training regime** | • Zero‑shot (just plug‑and‑play).<br>• Fine‑tune generator on retrieved‑augmented data (e.g., RAG‑T5).<br>• End‑to‑end training of retriever + generator (e.g., DPR + BART). | Fine‑tuning can teach the model to better use evidence and cite sources, but requires labeled data. |

---

## Typical Applications

| Domain | Example Use‑Case |
|--------|------------------|
| **Customer support** | Retrieve relevant KB articles, then generate a personalized answer. |
| **Legal / compliance** | Pull statutes, case law, or policy docs, then produce a concise legal opinion with citations. |
| **Scientific research** | Search a corpus of papers
