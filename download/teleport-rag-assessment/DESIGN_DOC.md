# RAG Architecture & Scaling Document

## 1. Similarity Metric Selection

**Choice: Cosine Similarity (via Inner Product of Normalized Vectors)**

For this system, we normalize the generated embeddings to unit length (L2 norm) and compute the Dot Product using `FAISS.IndexFlatIP`. Mathematically, the inner product of two unit vectors is identically equal to the **Cosine Similarity**.

### Why Cosine Similarity over Euclidean (L2) Distance?
1. **Context Over Magnitude**: Cosine similarity measures the *angle* between vectors, representing semantic orientation, whereas Euclidean distance measures absolute positional difference. In text search, a document can double in length and significantly increase its Euclidean distance from the query while remaining semantically identical (retaining identical cosine orientation).
2. **Scale Invariance**: Cosine similarity limits our score range to `[-1, 1]`, making benchmark normalization and dynamic thresholding significantly simpler to implement in application logic.
3. **Performance**: Modern dense vector models (including `textembedding-gecko`) are trained to maximize dot-product similarity. By pre-normalizing, we use highly optimized CPU/GPU Matrix Multiplication hardware loops for max speed.

---

## 2. Production Scale Strategy (Migration to Vertex AI)

While this assessment demonstrates a high-fidelity local mockup using `sentence-transformers` and `FAISS`, migrating to the full production GCP ecosystem is structured as follows:

### Step 1: Infrastructure Upgrade
- **Vector Storage**: Migrate `FAISS.Index` to **Vertex AI Vector Search** (formerly Matching Engine). 
- **Algorithm**: Vertex AI utilizes Approximate Nearest Neighbors (ANN) via ScaNN (Scalable Nearest Neighbors) or HNSW graph indexes, enabling sub-millisecond retrieval speeds across millions of documents.

### Step 2: Seamless Integration Migration
1. **Data Persistence**: Move raw metadata from RAM into a persistent GCP database (e.g., **AlloyDB** or **Firestore**) and only save vector IDs in the Vector Search index.
2. **Pipeline Execution**:
   - Replace the `SentenceTransformer` embedder in `src/embeddings.py` by flipping the internal flag to use `vertexai.language_models.TextEmbeddingModel` natively.
   - Replace FAISS disk reads with gRPC requests to the Vertex AI `IndexEndpoint`.
3. **Query Expansion (LLM)**: Promote our local generative mocks to real `GenerativeModel("gemini-1.5-pro")` endpoints, which adds multi-turn reasoning, few-shot prompts, and superior context windows for transforming incoming queries.

### Architectural Diagram (Production)
```mermaid
graph LR
  A[Client Query] --> B[Query Expansion: Gemini]
  B --> C[Vector Generation: gecko@001]
  C --> D[Vertex AI Vector Search]
  D --> E[Retrieval Ranking]
  E --> F[Client Response]
```
