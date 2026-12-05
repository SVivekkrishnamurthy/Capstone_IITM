# Run 03

- **When:** 2026-12-05 19:08 UTC
- **Model:** openai/gpt-oss-120b · temperature 0
- **System prompt:** 
You are a helpful AI assistant.
Answer accurately and clearly.
If you are uncertain, acknowledge it.

- **Tokens:** 103 in / 1000 out · finish: length

## Question

How do vector databases help retrieve relevant documents?

## Answer

### In a nutshell
A **vector database** stores each document (or chunk of a document) as a high‑dimensional numeric vector—its *embedding*. When you ask a question, the query is turned into a vector too. The database then finds the stored vectors that are **closest** to the query vector, returning the documents that are most semantically similar.

---

## 1. From text to vectors

| Step | What happens | Why it matters |
|------|--------------|----------------|
| **Tokenization** | Text → words/sub‑words → IDs | Turns raw text into a format a model can read |
| **Embedding model** (e.g., BERT, OpenAI’s `text‑embedding‑ada‑002`) | The model maps the token IDs to a fixed‑size dense vector (often 256‑1536 dimensions) | Captures the *meaning* of the text, not just exact words |
| **Normalization (optional)** | Vectors are often L2‑normalized to unit length | Makes cosine similarity equivalent to dot‑product, simplifying distance calculations |

The resulting vector lives in a geometric space where **similar meanings cluster together**. “Apple” the fruit and “banana” will be nearer to each other than to “car”.

---

## 2. Storing vectors in a specialized DB

| Feature | Traditional DB vs. Vector DB |
|---------|------------------------------|
| **Data type** | Rows of columns (strings, numbers) | Rows of high‑dimensional vectors + optional payload (metadata) |
| **Indexing** | B‑tree, hash, etc. (good for exact matches) | **Approximate Nearest Neighbor (ANN)** indexes (e.g., HNSW, IVF‑PQ, ScaNN) that can quickly locate vectors that are close in the embedding space |
| **Query language** | SQL with `WHERE`, `LIKE`, etc. | Vector similarity operators (`search`, `knn`, `cosine`, `euclidean`) plus regular filters |
| **Scalability** | Handles billions of rows, but similarity search is O(N) without special tricks | Designed to keep search **sub‑millisecond** even with millions‑to‑billions of vectors |

Popular open‑source vector stores: **FAISS**, **Annoy**, **HNSWlib**, **Milvus**, **Weaviate**, **Qdrant**, **Pinecone** (managed), **Vespa**, **RedisVector**, etc.

---

## 3. The retrieval pipeline

1. **Ingest / Indexing**  
   - Split each document into chunks (e.g., 200‑500 tokens).  
   - Compute an embedding for each chunk.  
   - Insert the vector + payload (doc‑id, chunk‑offset, tags) into the vector DB.  
   - The DB builds/updates its ANN index.

2. **Query time**  
   - User query → embedding (same model as ingestion).  
   - DB performs a **k‑nearest‑neighbors (k‑NN)** search: find the *k* stored vectors with the smallest distance (cosine, Euclidean, dot‑product).  
   - Return the associated payloads (original text, metadata).  
   - Optionally re‑rank with a cross‑encoder or LLM for higher precision.

3. **Post‑processing** (optional)  
   - **Hybrid search**: combine vector similarity with keyword filters (`WHERE author='Alice'`).  
   - **Reranking**: run a more expensive model on the top‑N results to improve relevance.  
   - **Fusion**: merge results from multiple indexes (e.g., different embedding models).

---

## 4. Why vector DBs improve relevance

| Challenge | Traditional keyword search | Vector‑based retrieval |
|-----------|----------------------------|------------------------|
| **Synonymy** (different words, same meaning) | Misses matches unless synonyms are indexed explicitly. | Embeddings place synonyms close together → they are retrieved. |
| **Polysemy** (same word, different meanings) | Context‑free; may return unrelated docs. | Contextual embeddings capture the sense from surrounding words, so only the right sense is close. |
| **Semantic nuance** (e.g., “budget‑friendly” vs. “expensive”) | Requires handcrafted rules or fuzzy matching. | The distance in embedding space reflects nuanced semantic differences. |
| **Long‑tail queries** (rare phrasing) | Low recall because exact terms rarely appear. | Even a single
