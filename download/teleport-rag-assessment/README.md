# Context-Aware Retrieval Engine

A local Retrieval-Augmented Generation (RAG) pipeline that demonstrates semantic search with two retrieval strategies and comprehensive benchmarking.

## Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  Embedding       │     │  Vector Store     │     │  Retrieval       │
│  Module          │────▶│  (FAISS)          │────▶│  Strategies      │
│                  │     │                   │     │                  │
│  - Local Model   │     │  - IndexFlatIP    │     │  - Strategy A    │
│  - Vertex AI Mock│     │  - Cosine Sim     │     │  - Strategy B    │
└─────────────────┘     └──────────────────┘     └─────────────────┘
                                                          │
                                                          ▼
                                                ┌─────────────────┐
                                                │  Pipeline        │
                                                │  (Orchestrator)  │
                                                │                  │
                                                │  - Ingestion     │
                                                │  - Search        │
                                                │  - Benchmarking  │
                                                └─────────────────┘
```

## Project Structure

```
teleport-rag-assessment/
├── main.py                          # Entry point: runs benchmark & generates report
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── retrieval_benchmark.md           # Strategy A vs B comparison output
├── src/
│   ├── __init__.py
│   ├── embeddings.py                # Embedding models + Vertex AI mocks
│   ├── storage.py                   # FAISS vector store
│   ├── retrieval.py                 # Strategy A & B implementations
│   └── pipeline.py                  # Orchestration class
├── data/
│   └── sample_documents.py          # 10 technical paragraphs (dataset)
└── tests/
    ├── __init__.py
    ├── test_embeddings.py           # 18 tests for embedding module
    ├── test_storage.py              # 12 tests for vector store
    ├── test_retrieval.py            # 12 tests for retrieval strategies
    └── test_pipeline.py             # 16 tests for pipeline integration
```

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the benchmark (generates retrieval_benchmark.md)
python main.py

# Run the test suite
pytest tests/ -v
```

## Retrieval Strategies

### Strategy A: Raw Vector Search
The user query is directly embedded using the sentence-transformers model, and the resulting vector is used to search the FAISS index for the top-K most similar documents. This is the baseline approach — simple, fast, and effective for well-phrased queries.

### Strategy B: AI-Enhanced Retrieval (Query Expansion)
Before embedding, a generative model (mocked Gemini Pro) rewrites the user query into a richer, more descriptive format. The expanded query adds synonyms, related technical terms, and contextual signals that improve the semantic match between the query and stored documents. The expanded query is then embedded and searched the same way as Strategy A.

**Why query expansion helps:** Users often phrase queries differently from how information is written in documents. A short query like "peak load" misses terms like "auto-scaling", "throttling", and "rate limiting" that appear in relevant documents. Query expansion bridges this vocabulary gap.

## Similarity Metric: Cosine Similarity vs. Euclidean Distance

### Choice: Cosine Similarity

This implementation uses **cosine similarity** as the primary similarity metric. Here's the rationale:

| Criterion | Cosine Similarity | Euclidean Distance |
|-----------|-------------------|-------------------|
| **What it measures** | Angle between vectors (direction alignment) | Straight-line distance between vector endpoints |
| **Scale invariance** | ✅ Normalized — magnitude doesn't matter | ❌ Affected by vector magnitude |
| **Range** | [-1, 1] — intuitive interpretation | [0, ∞) — unbounded, harder to interpret |
| **Suitability for embeddings** | ✅ Designed for normalized embeddings | ⚠️ Requires normalization for fair comparison |
| **Standard in NLP** | ✅ Industry standard for text embeddings | ❌ Less common in semantic search |

### Why Cosine Similarity is preferred for this use case:

1. **Embedding normalization**: The sentence-transformers model (`all-MiniLM-L6-v2`) produces L2-normalized vectors. For normalized vectors, cosine similarity equals the inner product, making computation efficient with FAISS's `IndexFlatIP`.

2. **Semantic focus**: We care about the *direction* of the embedding (what concept it represents), not its magnitude. Two embeddings pointing in the same direction represent the same concept regardless of their scale. Cosine similarity captures exactly this.

3. **Cross-query comparability**: Cosine similarity scores are bounded in [-1, 1], making it possible to compare relevance scores across different queries. Euclidean distances are unbounded and vary with embedding dimensionality, making cross-query comparison meaningless.

4. **Production alignment**: Vertex AI Vector Search (Matching Engine) uses DOT_PRODUCT (equivalent to cosine similarity for normalized vectors) as its default distance measure. Using cosine similarity locally ensures consistency when migrating to production.

### When Euclidean Distance might be preferable:

- When embeddings are **not normalized** and you want to capture magnitude differences (e.g., longer, more detailed documents may have larger embedding norms).
- When working with **positional embeddings** where absolute distance in the vector space matters (e.g., image embeddings in a specific feature space).
- For **clustering** algorithms (k-means) where Euclidean distance is the natural metric.

## Migrating to Vertex AI Vector Search (Matching Engine)

### Current Architecture (Local)

```
User Query → sentence-transformers → FAISS IndexFlatIP → Top-K Results
```

### Target Architecture (GCP Production)

```
User Query → textembedding-gecko@001 → Vertex AI Vector Search → Top-K Results
```

### Migration Steps

#### 1. Replace the Embedding Model

**Current (local):**
```python
from src.embeddings import LocalEmbeddingModel
model = LocalEmbeddingModel()  # sentence-transformers/all-MiniLM-L6-v2
```

**Production (GCP):**
```python
from vertexai.language_models import TextEmbeddingModel
model = TextEmbeddingModel.from_pretrained("textembedding-gecko@001")
embeddings = model.get_embeddings(["your text here"])
# Each result has .values (list[float]) and .statistics.token_count
```

**Key differences:**
- `textembedding-gecko@001` produces 768-dimensional vectors (vs. 384 for all-MiniLM-L6-v2).
- The `get_embeddings()` API returns objects with `.values` and `.statistics` attributes.
- Rate limit: 1500 requests/minute for the gecko model. Batch requests for efficiency.
- Cost: $0.0001 per 1,000 characters (as of 2024).

#### 2. Replace the Vector Store with Vertex AI Vector Search

**Current (local FAISS):**
```python
from src.storage import FAISSVectorStore
store = FAISSVectorStore(dimension=384)
store.add_documents(documents, vectors)
results = store.search(query_vector, top_k=3)
```

**Production (Vertex AI Vector Search):**
```python
from google.cloud import aiplatform
from vertexai.matching_engine import MatchingEngineIndex, MatchingEngineIndexEndpoint

# Create an index
index = MatchingEngineIndex.create(
    display_name="rag-index",
    dimensions=768,  # gecko dimension
    approximate_neighbors_count=10,
    distance_measure_type="DOT_PRODUCT_DISTANCE",
    index_update_method="STREAMING",  # For real-time updates
)

# Deploy to an endpoint
endpoint = MatchingEngineIndexEndpoint.create(
    display_name="rag-endpoint",
    public_endpoint_enabled=True,
)
endpoint.deploy_index(index=index, deployed_index_id="rag-deployed")

# Query
results = endpoint.find_neighbors(
    deployed_index_id="rag-deployed",
    queries=[query_vector],
    num_neighbors=3,
)
```

**Key considerations:**
- **Index type**: Choose between **Batch** (updated periodically) and **Streaming** (real-time updates). For RAG with frequent ingestion, use Streaming.
- **Distance measure**: Use `DOT_PRODUCT_DISTANCE` for cosine similarity with normalized vectors.
- **Approximate search**: Vertex AI uses ScaNN (Scalable Nearest Neighbors) for efficient approximate search, which trades a small amount of recall for significantly better latency at scale.
- **Index sizing**: Minimum 1,000 vectors for a Streaming index. For smaller datasets, use Batch or keep FAISS locally.

#### 3. Replace the Generative Model for Query Expansion

**Current (mocked):**
```python
from src.embeddings import MockVertexGenerativeModel
gen_model = MockVertexGenerativeModel()
```

**Production (GCP):**
```python
from vertexai.language_models import GenerativeModel
gen_model = GenerativeModel("gemini-pro")
response = gen_model.predict(prompt)
expanded_query = response.text
```

**Considerations:**
- Add **safety settings** to filter inappropriate expansions.
- Set **temperature** low (0.1-0.3) for deterministic, focused expansions.
- Add **output parsing** to handle edge cases where the model adds preamble/explanation.
- Implement **caching** for repeated queries to reduce cost and latency.

#### 4. Infrastructure & Operations

| Aspect | Local (Current) | Production (GCP) |
|--------|----------------|-------------------|
| **Embedding generation** | CPU (sentence-transformers) | Vertex AI API (GPU-backed) |
| **Vector storage** | FAISS in-memory | Vertex AI Vector Search (distributed) |
| **Query expansion** | Rule-based mock | Gemini Pro API |
| **Scalability** | Single machine | Auto-scaling, multi-region |
| **Persistence** | File-based (save/load) | Managed service (automatic) |
| **Monitoring** | Python logging | Cloud Monitoring + Cloud Logging |
| **Cost** | Free (compute only) | Pay-per-use (API calls + index serving) |

#### 5. Production Best Practices

1. **Embedding caching**: Cache embeddings for frequently queried texts to reduce API calls.
2. **Hybrid search**: Combine semantic (vector) search with keyword (BM25) search for better coverage of exact matches.
3. **Re-ranking**: Use a cross-encoder model to re-rank the top-K results for improved precision.
4. **Index refresh strategy**: Define SLA for how quickly new documents should be searchable (Streaming: seconds, Batch: hours).
5. **Multi-modal**: Extend to image embeddings using Vertex AI's multimodal embedding models.
6. **Guardrails**: Add content safety filters on both ingestion and retrieval to prevent returning harmful content.

## Mock Design

The Vertex AI SDK mocks are designed to mirror the real GCP interfaces:

### MockVertexTextEmbeddingModel
```python
# Production code:
from vertexai.language_models import TextEmbeddingModel
model = TextEmbeddingModel.from_pretrained("textembedding-gecko@001")

# Test code (drop-in replacement):
from src.embeddings import MockVertexTextEmbeddingModel
model = MockVertexTextEmbeddingModel("textembedding-gecko@001")

# Same interface:
embeddings = model.get_embeddings(["Hello world"])
# Returns list of objects with .values and .statistics.token_count
```

### MockVertexGenerativeModel
```python
# Production code:
from vertexai.language_models import GenerativeModel
model = GenerativeModel("gemini-pro")

# Test code (drop-in replacement):
from src.embeddings import MockVertexGenerativeModel
model = MockVertexGenerativeModel("gemini-pro")

# Same interface:
response = model.predict("Expand this query: ...")
# Returns object with .text attribute
```

The mocks delegate to local sentence-transformers and rule-based expansion logic respectively, enabling full pipeline testing without GCP credentials or network access.

## Test Coverage

| Module | Tests | Coverage |
|--------|-------|----------|
| `src/embeddings.py` | 18 | Local model, Vertex AI mocks, query expansion |
| `src/storage.py` | 12 | Ingestion, search, save/load, edge cases |
| `src/retrieval.py` | 12 | Strategy A, Strategy B, comparison |
| `src/pipeline.py` | 16 | Full pipeline, benchmarking, mocking verification |
| **Total** | **58** | |

Run with: `pytest tests/ -v`
