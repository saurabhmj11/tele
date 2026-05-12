"""
Tests for the Embedding module.

Verifies:
  - LocalEmbeddingModel produces correct-dimensional vectors
  - MockVertexTextEmbeddingModel mirrors the Vertex AI SDK interface
  - MockVertexGenerativeModel returns expanded queries
  - Embedding vectors are L2-normalized
"""

import pytest
import numpy as np

from src.embeddings import (
    LocalEmbeddingModel,
    MockVertexGenerativeModel,
    MockVertexTextEmbeddingModel,
)


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def local_model():
    """Provide a LocalEmbeddingModel instance."""
    return LocalEmbeddingModel()


@pytest.fixture
def mock_vertex_model():
    """Provide a MockVertexTextEmbeddingModel instance."""
    return MockVertexTextEmbeddingModel()


@pytest.fixture
def mock_gen_model():
    """Provide a MockVertexGenerativeModel instance."""
    return MockVertexGenerativeModel()


# ---------------------------------------------------------------------------
# LocalEmbeddingModel tests
# ---------------------------------------------------------------------------

class TestLocalEmbeddingModel:
    """Tests for the local sentence-transformers embedding model."""

    def test_model_name(self, local_model):
        """The model name should be a non-empty string."""
        assert isinstance(local_model.model_name, str)
        assert len(local_model.model_name) > 0

    def test_dimension(self, local_model):
        """The embedding dimension should be a positive integer."""
        dim = local_model.dimension
        assert isinstance(dim, int)
        assert dim > 0

    def test_embed_single(self, local_model):
        """embed_single should return one EmbeddingResult with the correct shape."""
        result = local_model.embed_single("Hello world")
        assert result.text == "Hello world"
        assert result.vector.shape == (local_model.dimension,)
        assert result.vector.dtype == np.float32

    def test_embed_batch(self, local_model):
        """embed should return the correct number of results."""
        texts = ["Hello", "World", "Test"]
        results = local_model.embed(texts)
        assert len(results) == 3
        for r, t in zip(results, texts):
            assert r.text == t
            assert r.vector.shape == (local_model.dimension,)

    def test_vectors_l2_normalized(self, local_model):
        """All embedding vectors should be L2-normalized (cosine-ready)."""
        results = local_model.embed(["Test sentence", "Another test"])
        for r in results:
            norm = np.linalg.norm(r.vector)
            assert abs(norm - 1.0) < 1e-5, f"Vector L2 norm = {norm}, expected ~1.0"

    def test_similar_texts_high_similarity(self, local_model):
        """Semantically similar texts should have high cosine similarity."""
        results = local_model.embed([
            "The system handles peak load with auto-scaling.",
            "How does the system manage high traffic surges?",
        ])
        sim = np.dot(results[0].vector, results[1].vector)
        assert sim > 0.3, f"Similarity = {sim}, expected > 0.3"

    def test_dissimilar_texts_lower_similarity(self, local_model):
        """Semantically dissimilar texts should have lower cosine similarity."""
        results = local_model.embed([
            "The system handles peak load with auto-scaling.",
            "Cats enjoy sleeping in sunny windowsills.",
        ])
        sim = np.dot(results[0].vector, results[1].vector)
        # Just verify it's lower than the similar-text similarity
        similar_results = local_model.embed([
            "The system handles peak load with auto-scaling.",
            "How does the system manage high traffic surges?",
        ])
        sim_similar = np.dot(similar_results[0].vector, similar_results[1].vector)
        assert sim < sim_similar


# ---------------------------------------------------------------------------
# MockVertexTextEmbeddingModel tests
# ---------------------------------------------------------------------------

class TestMockVertexTextEmbeddingModel:
    """Tests for the Vertex AI TextEmbeddingModel mock."""

    def test_model_id(self, mock_vertex_model):
        """The mock should report the Vertex AI model ID."""
        assert mock_vertex_model.model_name == "textembedding-gecko@001"

    def test_dimension(self, mock_vertex_model):
        """The mock should expose a valid dimension."""
        assert mock_vertex_model.dimension > 0

    def test_get_embeddings_interface(self, mock_vertex_model):
        """
        get_embeddings should return a list of objects with .values
        and .statistics.token_count — matching the Vertex AI SDK.
        """
        results = mock_vertex_model.get_embeddings(["Hello", "World"])
        assert len(results) == 2
        for r in results:
            assert hasattr(r, "values")
            assert isinstance(r.values, list)
            assert len(r.values) == mock_vertex_model.dimension
            assert hasattr(r, "statistics")
            assert hasattr(r.statistics, "token_count")
            assert r.statistics.token_count > 0

    def test_embed_interface(self, mock_vertex_model):
        """embed should return EmbeddingResult objects (internal interface)."""
        results = mock_vertex_model.embed(["Test"])
        assert len(results) == 1
        assert results[0].vector.shape == (mock_vertex_model.dimension,)


# ---------------------------------------------------------------------------
# MockVertexGenerativeModel tests
# ---------------------------------------------------------------------------

class TestMockVertexGenerativeModel:
    """Tests for the Vertex AI GenerativeModel mock (query expansion)."""

    def test_predict_returns_response(self, mock_gen_model):
        """predict should return an object with a .text attribute."""
        response = mock_gen_model.predict("How does the system handle peak load?")
        assert hasattr(response, "text")
        assert isinstance(response.text, str)
        assert len(response.text) > 0

    def test_peak_load_expansion(self, mock_gen_model):
        """The 'peak load' keyword should trigger a specific expansion template."""
        response = mock_gen_model.predict("How does the system handle peak load?")
        assert "auto-scaling" in response.text.lower() or "load balancing" in response.text.lower()

    def test_error_expansion(self, mock_gen_model):
        """The 'error' keyword should trigger an error-handling expansion."""
        response = mock_gen_model.predict("How does error handling work?")
        assert "error" in response.text.lower()

    def test_security_expansion(self, mock_gen_model):
        """The 'security' keyword should trigger a security-related expansion."""
        response = mock_gen_model.predict("How is security managed?")
        assert "security" in response.text.lower() or "authentication" in response.text.lower()

    def test_generic_expansion(self, mock_gen_model):
        """A query without matching keywords should get a generic expansion."""
        response = mock_gen_model.predict("What is the deployment strategy?")
        assert len(response.text) > len("What is the deployment strategy?")
        assert "implementation" in response.text.lower() or "architectural" in response.text.lower()

    def test_model_name(self, mock_gen_model):
        """The model should report its configured name."""
        assert mock_gen_model.model_name == "gemini-pro"
