"""
Retrieval Module - Implements Strategy A (Raw Vector Search) and
Strategy B (AI-Enhanced Retrieval with Query Expansion).

Strategy A: Directly embeds the user query and performs a similarity search.
Strategy B: Uses a generative model to rewrite/expand the query into a richer,
            embedding-friendly format before performing the search.
"""

from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Dict, List, Optional

from src.embeddings import BaseEmbeddingModel, MockVertexGenerativeModel
from src.storage import FAISSVectorStore, SearchResult

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Retrieval strategy interface
# ---------------------------------------------------------------------------

class RetrievalStrategy(ABC):
    """Abstract base class for retrieval strategies."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable strategy name."""

    @abstractmethod
    def retrieve(
        self,
        query: str,
        top_k: int = 3,
    ) -> List[SearchResult]:
        """
        Retrieve the top-K most relevant documents for the given query.

        Args:
            query: The user's search query.
            top_k: Number of results to return.

        Returns:
            List of SearchResult objects sorted by descending relevance.
        """


# ---------------------------------------------------------------------------
# Strategy A: Raw Vector Search
# ---------------------------------------------------------------------------

class RawVectorSearch(RetrievalStrategy):
    """
    Strategy A — Traditional embedding-based similarity search.

    The user query is directly embedded using the configured embedding model,
    and the resulting vector is used to search the FAISS index.  This is the
    simplest retrieval approach and serves as the baseline.
    """

    def __init__(
        self,
        embedding_model: BaseEmbeddingModel,
        vector_store: FAISSVectorStore,
    ):
        self._embedding_model = embedding_model
        self._vector_store = vector_store

    @property
    def name(self) -> str:
        return "Strategy A: Raw Vector Search"

    def retrieve(
        self,
        query: str,
        top_k: int = 3,
    ) -> List[SearchResult]:
        logger.debug("[Strategy A] Embedding query: %s", query)
        embedding_result = self._embedding_model.embed_single(query)
        results = self._vector_store.search(embedding_result.vector, top_k=top_k)
        logger.debug("[Strategy A] Retrieved %d results", len(results))
        return results


# ---------------------------------------------------------------------------
# Strategy B: AI-Enhanced Retrieval (Query Expansion)
# ---------------------------------------------------------------------------

class AIEnhancedRetrieval(RetrievalStrategy):
    """
    Strategy B — AI-Enhanced Retrieval with Query Expansion.

    Before embedding the query, a generative model (mocked in our case)
    rewrites/expands the user query into a richer, more embedding-friendly
    format.  This expansion adds synonyms, related technical concepts, and
    context signals that improve the semantic match between the query and
    the stored documents.

    This mirrors production systems where an LLM rephrases the user's
    natural-language question into a form that maximizes retrieval quality.
    """

    def __init__(
        self,
        embedding_model: BaseEmbeddingModel,
        vector_store: FAISSVectorStore,
        generative_model: Optional[MockVertexGenerativeModel] = None,
    ):
        self._embedding_model = embedding_model
        self._vector_store = vector_store
        self._generative_model = generative_model or MockVertexGenerativeModel()

    @property
    def name(self) -> str:
        return "Strategy B: AI-Enhanced Retrieval"

    def retrieve(
        self,
        query: str,
        top_k: int = 3,
    ) -> List[SearchResult]:
        # Step 1: Expand the query using the generative model
        logger.debug("[Strategy B] Expanding query: %s", query)
        expanded_query = self._expand_query(query)
        logger.debug("[Strategy B] Expanded query: %s", expanded_query)

        # Step 2: Embed the expanded query
        embedding_result = self._embedding_model.embed_single(expanded_query)

        # Step 3: Search the vector store
        results = self._vector_store.search(embedding_result.vector, top_k=top_k)
        logger.debug("[Strategy B] Retrieved %d results", len(results))
        return results

    def _expand_query(self, query: str) -> str:
        """
        Use the generative model to expand the query.

        The prompt instructs the model to rewrite the query into a more
        descriptive, embedding-friendly format while preserving the original
        intent.
        """
        prompt = (
            f"Rewrite the following query to be more descriptive and "
            f"embedding-friendly for semantic search. Add relevant technical "
            f"terms, synonyms, and context. Keep the original intent.\n\n"
            f"Original query: {query}\n\nExpanded query:"
        )
        response = self._generative_model.predict(prompt)
        return response.text.strip()
