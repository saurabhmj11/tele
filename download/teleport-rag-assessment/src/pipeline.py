"""
Pipeline Module - Orchestration class that manages the full RAG workflow.

The RAGPipeline class ties together:
  1. Embedding generation (via LocalEmbeddingModel or MockVertexTextEmbeddingModel)
  2. Document ingestion into the FAISS vector store
  3. Dual-strategy retrieval (Raw Vector Search + AI-Enhanced Retrieval)
  4. Benchmarking: Comparing Strategy A vs Strategy B across multiple queries
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

import numpy as np

from src.embeddings import (
    BaseEmbeddingModel,
    LocalEmbeddingModel,
    MockVertexGenerativeModel,
    MockVertexTextEmbeddingModel,
)
from src.retrieval import AIEnhancedRetrieval, RawVectorSearch, RetrievalStrategy
from src.storage import Document, FAISSVectorStore, SearchResult

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Benchmark data structures
# ---------------------------------------------------------------------------

@dataclass
class QueryBenchmark:
    """Comparison results for a single query across two strategies."""
    query: str
    strategy_a_results: List[SearchResult]
    strategy_b_results: List[SearchResult]
    strategy_a_expanded_query: Optional[str] = None  # Not used in Strategy A
    strategy_b_expanded_query: Optional[str] = None  # The expanded form used by Strategy B

    def to_dict(self) -> Dict[str, Any]:
        return {
            "query": self.query,
            "strategy_b_expanded_query": self.strategy_b_expanded_query,
            "strategy_a": {
                "strategy_name": "Raw Vector Search",
                "results": [
                    {
                        "doc_id": r.doc_id,
                        "score": round(r.score, 4),
                        "text": r.text[:200] + ("..." if len(r.text) > 200 else ""),
                        "metadata": r.metadata,
                    }
                    for r in self.strategy_a_results
                ],
            },
            "strategy_b": {
                "strategy_name": "AI-Enhanced Retrieval",
                "results": [
                    {
                        "doc_id": r.doc_id,
                        "score": round(r.score, 4),
                        "text": r.text[:200] + ("..." if len(r.text) > 200 else ""),
                        "metadata": r.metadata,
                    }
                    for r in self.strategy_b_results
                ],
            },
        }


# ---------------------------------------------------------------------------
# RAG Pipeline
# ---------------------------------------------------------------------------

class RAGPipeline:
    """
    Orchestration class that manages the full RAG workflow.

    Usage:
        pipeline = RAGPipeline()
        pipeline.ingest(documents)
        results_a = pipeline.search("query", strategy="raw")
        results_b = pipeline.search("query", strategy="enhanced")
        benchmark = pipeline.benchmark(queries)
    """

    def __init__(
        self,
        embedding_model: Optional[BaseEmbeddingModel] = None,
        generative_model: Optional[MockVertexGenerativeModel] = None,
        use_vertex_mock: bool = True,
    ):
        """
        Initialize the RAG pipeline.

        Args:
            embedding_model: Custom embedding model. If None, uses
                MockVertexTextEmbeddingModel (which delegates to local
                sentence-transformers under the hood).
            generative_model: Custom generative model for query expansion.
                If None, creates a MockVertexGenerativeModel.
            use_vertex_mock: If True (default), wraps the embedding model in
                the Vertex AI mock interface.
        """
        if embedding_model is not None:
            self._embedding_model = embedding_model
        elif use_vertex_mock:
            self._embedding_model = MockVertexTextEmbeddingModel()
        else:
            self._embedding_model = LocalEmbeddingModel()

        self._generative_model = generative_model or MockVertexGenerativeModel()
        self._vector_store: Optional[FAISSVectorStore] = None
        self._documents: List[Document] = []

        # Retrieval strategies (initialized after ingestion)
        self._strategy_a: Optional[RawVectorSearch] = None
        self._strategy_b: Optional[AIEnhancedRetrieval] = None

    # ----- Ingestion -----

    def ingest(self, documents: List[Document], chunk_size: int = 0):
        """
        Ingest documents into the pipeline.

        Steps:
          1. Generate embeddings for all document texts.
          2. Initialize the FAISS vector store.
          3. Add documents and their vectors to the store.
          4. Initialize retrieval strategies.

        Args:
            documents: List of Document objects to ingest.
            chunk_size: If > 0, split long documents into chunks of this
                        many characters. 0 means no chunking.
        """
        if chunk_size > 0:
            documents = self._chunk_documents(documents, chunk_size)

        self._documents = documents
        logger.info("Ingesting %d documents...", len(documents))

        # Generate embeddings
        texts = [doc.text for doc in documents]
        embedding_results = self._embedding_model.embed(texts)
        vectors = np.array([r.vector for r in embedding_results])

        # Initialize vector store
        dim = self._embedding_model.dimension
        self._vector_store = FAISSVectorStore(dimension=dim)
        self._vector_store.add_documents(documents, vectors)

        # Initialize retrieval strategies
        self._strategy_a = RawVectorSearch(
            embedding_model=self._embedding_model,
            vector_store=self._vector_store,
        )
        self._strategy_b = AIEnhancedRetrieval(
            embedding_model=self._embedding_model,
            vector_store=self._vector_store,
            generative_model=self._generative_model,
        )

        logger.info("Ingestion complete. Vector store has %d documents.",
                     self._vector_store.document_count)

    def _chunk_documents(
        self, documents: List[Document], chunk_size: int
    ) -> List[Document]:
        """Split long documents into smaller chunks."""
        chunked = []
        for doc in documents:
            if len(doc.text) <= chunk_size:
                chunked.append(doc)
            else:
                # Simple character-based chunking with overlap
                overlap = chunk_size // 5  # 20% overlap
                start = 0
                chunk_idx = 0
                while start < len(doc.text):
                    end = min(start + chunk_size, len(doc.text))
                    chunk_text = doc.text[start:end]
                    chunk_doc = Document(
                        text=chunk_text,
                        doc_id=f"{doc.doc_id}_chunk{chunk_idx}",
                        metadata={**doc.metadata, "chunk_index": chunk_idx, "parent_id": doc.doc_id},
                    )
                    chunked.append(chunk_doc)
                    start += chunk_size - overlap
                    chunk_idx += 1
        return chunked

    # ----- Search -----

    def search(
        self,
        query: str,
        strategy: str = "raw",
        top_k: int = 3,
    ) -> List[SearchResult]:
        """
        Search for relevant documents using the specified strategy.

        Args:
            query: The search query.
            strategy: "raw" for Strategy A, "enhanced" for Strategy B.
            top_k: Number of results to return.

        Returns:
            List of SearchResult objects.
        """
        if self._vector_store is None:
            raise RuntimeError("No documents ingested. Call ingest() first.")

        if strategy == "raw":
            return self._strategy_a.retrieve(query, top_k=top_k)
        elif strategy == "enhanced":
            return self._strategy_b.retrieve(query, top_k=top_k)
        else:
            raise ValueError(f"Unknown strategy: {strategy}. Use 'raw' or 'enhanced'.")

    # ----- Benchmarking -----

    def benchmark(
        self,
        queries: List[str],
        top_k: int = 3,
    ) -> List[QueryBenchmark]:
        """
        Run a benchmark comparing Strategy A vs Strategy B for each query.

        Args:
            queries: List of user queries to benchmark.
            top_k: Number of results per query per strategy.

        Returns:
            List of QueryBenchmark objects with comparison data.
        """
        if self._vector_store is None:
            raise RuntimeError("No documents ingested. Call ingest() first.")

        benchmarks = []
        for query in queries:
            logger.info("Benchmarking query: %s", query)

            # Strategy A: Raw Vector Search
            results_a = self._strategy_a.retrieve(query, top_k=top_k)

            # Strategy B: AI-Enhanced Retrieval
            results_b = self._strategy_b.retrieve(query, top_k=top_k)

            # Get the expanded query used by Strategy B
            expanded = self._generative_model.predict(
                f"Rewrite the following query to be more descriptive and "
                f"embedding-friendly for semantic search. Add relevant technical "
                f"terms, synonyms, and context. Keep the original intent.\n\n"
                f"Original query: {query}\n\nExpanded query:"
            ).text.strip()

            benchmark = QueryBenchmark(
                query=query,
                strategy_a_results=results_a,
                strategy_b_results=results_b,
                strategy_b_expanded_query=expanded,
            )
            benchmarks.append(benchmark)

        return benchmarks

    def benchmark_to_json(
        self,
        queries: List[str],
        top_k: int = 3,
    ) -> str:
        """Run benchmark and return results as a JSON string."""
        benchmarks = self.benchmark(queries, top_k=top_k)
        data = [b.to_dict() for b in benchmarks]
        return json.dumps(data, indent=2, ensure_ascii=False)

    def benchmark_to_table(
        self,
        queries: List[str],
        top_k: int = 3,
    ) -> str:
        """Run benchmark and return results as a formatted text table."""
        benchmarks = self.benchmark(queries, top_k=top_k)
        lines = []

        for bm in benchmarks:
            lines.append("=" * 80)
            lines.append(f"QUERY: \"{bm.query}\"")
            if bm.strategy_b_expanded_query:
                lines.append(f"EXPANDED: \"{bm.strategy_b_expanded_query}\"")
            lines.append("-" * 80)

            # Strategy A results
            lines.append(f"\n  Strategy A — Raw Vector Search:")
            for i, r in enumerate(bm.strategy_a_results, 1):
                lines.append(f"    [{i}] (score: {r.score:.4f}) {r.doc_id}: {r.text[:120]}...")

            # Strategy B results
            lines.append(f"\n  Strategy B — AI-Enhanced Retrieval:")
            for i, r in enumerate(bm.strategy_b_results, 1):
                lines.append(f"    [{i}] (score: {r.score:.4f}) {r.doc_id}: {r.text[:120]}...")

            lines.append("")

        return "\n".join(lines)

    # ----- Persistence -----

    def save(self, directory: str):
        """Save the pipeline state (vector store) to disk."""
        if self._vector_store is None:
            raise RuntimeError("No documents ingested. Call ingest() first.")
        self._vector_store.save(directory)

    # ----- Properties -----

    @property
    def document_count(self) -> int:
        """Return the number of documents in the pipeline."""
        if self._vector_store is None:
            return 0
        return self._vector_store.document_count
