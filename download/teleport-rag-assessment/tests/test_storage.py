"""
Tests for the Vector Storage module.

Verifies:
  - Document ingestion adds vectors and metadata correctly
  - Search returns results sorted by descending similarity
  - Search with top_k limits result count
  - Save/load round-trips preserve data integrity
  - Edge cases: empty store, single document, query identical to stored doc
"""

import os
import tempfile

import numpy as np
import pytest

from src.storage import Document, FAISSVectorStore, SearchResult


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _make_store_with_docs(n_docs: int = 5, dim: int = 8) -> FAISSVectorStore:
    """Create a store with n_docs random-normalized vectors."""
    store = FAISSVectorStore(dimension=dim)
    docs = [
        Document(doc_id=f"doc_{i:03d}", text=f"Document text number {i}")
        for i in range(n_docs)
    ]
    rng = np.random.default_rng(42)
    vectors = rng.standard_normal((n_docs, dim)).astype(np.float32)
    # L2-normalize
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    vectors = vectors / norms
    store.add_documents(docs, vectors)
    return store


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def small_store():
    """A store with 5 documents of dimension 8."""
    return _make_store_with_docs(5, 8)


@pytest.fixture
def empty_store():
    """An empty store with dimension 8."""
    return FAISSVectorStore(dimension=8)


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

class TestFAISSVectorStore:
    """Tests for the FAISS-backed vector store."""

    def test_document_count(self, small_store):
        """document_count should reflect the number of ingested documents."""
        assert small_store.document_count == 5

    def test_empty_store_document_count(self, empty_store):
        """An empty store should have 0 documents."""
        assert empty_store.document_count == 0

    def test_get_document(self, small_store):
        """get_document should return the correct document by ID."""
        doc = small_store.get_document("doc_000")
        assert doc is not None
        assert doc.text == "Document text number 0"

    def test_get_document_not_found(self, small_store):
        """get_document should return None for non-existent IDs."""
        assert small_store.get_document("nonexistent") is None

    def test_search_returns_results(self, small_store):
        """search should return results for a valid query vector."""
        dim = small_store.dimension
        rng = np.random.default_rng(99)
        query = rng.standard_normal(dim).astype(np.float32)
        query = query / np.linalg.norm(query)
        results = small_store.search(query, top_k=3)
        assert len(results) == 3
        for r in results:
            assert isinstance(r, SearchResult)
            assert isinstance(r.score, float)  # Scores can be negative with random vectors

    def test_search_sorted_by_score(self, small_store):
        """Results should be sorted by descending similarity score."""
        dim = small_store.dimension
        rng = np.random.default_rng(99)
        query = rng.standard_normal(dim).astype(np.float32)
        query = query / np.linalg.norm(query)
        results = small_store.search(query, top_k=5)
        scores = [r.score for r in results]
        assert scores == sorted(scores, reverse=True)

    def test_search_top_k_limits_results(self, small_store):
        """top_k should limit the number of returned results."""
        dim = small_store.dimension
        rng = np.random.default_rng(99)
        query = rng.standard_normal(dim).astype(np.float32)
        query = query / np.linalg.norm(query)
        results = small_store.search(query, top_k=2)
        assert len(results) == 2

    def test_search_top_k_exceeds_docs(self, small_store):
        """top_k greater than document count should return all docs."""
        dim = small_store.dimension
        rng = np.random.default_rng(99)
        query = rng.standard_normal(dim).astype(np.float32)
        query = query / np.linalg.norm(query)
        results = small_store.search(query, top_k=100)
        assert len(results) == 5

    def test_search_empty_store(self, empty_store):
        """search on an empty store should return an empty list."""
        dim = empty_store.dimension
        query = np.zeros(dim, dtype=np.float32)
        query[0] = 1.0  # unit vector
        results = empty_store.search(query, top_k=3)
        assert results == []

    def test_add_documents_dimension_mismatch(self, small_store):
        """Adding vectors with wrong dimension should raise an error."""
        docs = [Document(doc_id="bad", text="Bad vector")]
        bad_vectors = np.zeros((1, 999), dtype=np.float32)  # Wrong dimension
        with pytest.raises(AssertionError):
            small_store.add_documents(docs, bad_vectors)

    def test_save_and_load(self, small_store):
        """Save and load should preserve the store state."""
        with tempfile.TemporaryDirectory() as tmpdir:
            small_store.save(tmpdir)

            loaded = FAISSVectorStore.load(tmpdir)
            assert loaded.document_count == small_store.document_count

            # Verify documents are preserved
            for i in range(5):
                doc = loaded.get_document(f"doc_{i:03d}")
                assert doc is not None
                assert doc.text == f"Document text number {i}"

            # Verify search works on loaded store
            dim = loaded.dimension
            rng = np.random.default_rng(99)
            query = rng.standard_normal(dim).astype(np.float32)
            query = query / np.linalg.norm(query)
            results = loaded.search(query, top_k=3)
            assert len(results) == 3

    def test_identical_query_highest_score(self):
        """A query identical to a stored document should score highest for that doc."""
        dim = 8
        store = FAISSVectorStore(dimension=dim)
        docs = [
            Document(doc_id="alpha", text="Alpha document"),
            Document(doc_id="beta", text="Beta document"),
        ]
        rng = np.random.default_rng(42)
        vectors = rng.standard_normal((2, dim)).astype(np.float32)
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        vectors = vectors / norms
        store.add_documents(docs, vectors)

        # Query with the exact same vector as "alpha"
        results = store.search(vectors[0], top_k=2)
        assert results[0].doc_id == "alpha"
        assert abs(results[0].score - 1.0) < 1e-5  # Perfect match = cosine sim of 1.0
