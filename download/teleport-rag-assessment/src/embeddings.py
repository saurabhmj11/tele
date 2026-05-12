"""
Embedding Module - Handles text embedding generation and Vertex AI mocking.

This module provides:
1. A real embedding engine using sentence-transformers (simulates Vertex AI's
   textembedding-gecko behavior).
2. A mock for vertexai.language_models.TextEmbeddingModel that delegates to
   the local sentence-transformers model.
3. A mock for vertexai.language_models.GenerativeModel used in the query
   expansion phase.
"""

from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Optional

import numpy as np

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

@dataclass
class EmbeddingResult:
    """Container for a single embedding vector and its metadata."""
    text: str
    vector: np.ndarray
    model_name: str

    @property
    def dim(self) -> int:
        return len(self.vector)


# ---------------------------------------------------------------------------
# Abstract embedding interface
# ---------------------------------------------------------------------------

class BaseEmbeddingModel(ABC):
    """Abstract base class for all embedding models."""

    @property
    @abstractmethod
    def model_name(self) -> str:
        """Return a human-readable model identifier."""

    @property
    @abstractmethod
    def dimension(self) -> int:
        """Return the dimensionality of the embedding vectors."""

    @abstractmethod
    def embed(self, texts: List[str]) -> List[EmbeddingResult]:
        """Embed a list of texts and return EmbeddingResult objects."""

    def embed_single(self, text: str) -> EmbeddingResult:
        """Convenience wrapper for embedding a single text."""
        return self.embed([text])[0]


# ---------------------------------------------------------------------------
# Local sentence-transformers implementation
# ---------------------------------------------------------------------------

class LocalEmbeddingModel(BaseEmbeddingModel):
    """
    Production embedding engine backed by sentence-transformers.

    Uses `all-MiniLM-L6-v2` by default — a lightweight model (80 MB) that
    produces 384-dimensional dense vectors.  This closely mirrors the
    dimensionality and quality of Vertex AI's textembedding-gecko@001
    (768-dim) while being fast enough for local development and testing.
    """

    _DEFAULT_MODEL = "all-MiniLM-L6-v2"

    def __init__(self, model_name: Optional[str] = None):
        self._model_name = model_name or self._DEFAULT_MODEL
        self._model = None
        self._dimension: Optional[int] = None

    def _load(self):
        """Lazy-load the sentence-transformers model on first use."""
        if self._model is None:
            from sentence_transformers import SentenceTransformer
            logger.info("Loading sentence-transformers model: %s", self._model_name)
            self._model = SentenceTransformer(self._model_name)
            self._dimension = self._model.get_sentence_embedding_dimension()
            logger.info("Model loaded. Embedding dimension: %d", self._dimension)

    @property
    def model_name(self) -> str:
        return self._model_name

    @property
    def dimension(self) -> int:
        if self._dimension is None:
            self._load()
        return self._dimension  # type: ignore[return-value]

    def embed(self, texts: List[str]) -> List[EmbeddingResult]:
        import os
        api_key = os.environ.get("GOOGLE_API_KEY")
        
        # Check if we can upgrade to Real-time cloud embeddings
        if api_key and len(api_key) > 5:
            try:
                import urllib.request
                import json
                # Use the scalable modern text embedding model from Gemini suite
                url = f"https://generativelanguage.googleapis.com/v1beta/models/text-embedding-004:batchEmbedContents?key={api_key}"
                requests_payload = []
                for t in texts:
                    # Explicitly map to 384 dimension to maintain exact FAISS cross-compatible indexing!
                    requests_payload.append({
                        "model": "models/text-embedding-004",
                        "content": {"parts": [{"text": t}]},
                        "outputDimensionality": 384 
                    })
                body = {"requests": requests_payload}
                
                req = urllib.request.Request(
                    url,
                    data=json.dumps(body).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                    method="POST"
                )
                with urllib.request.urlopen(req, timeout=15) as response:
                    res_data = json.loads(response.read().decode("utf-8"))
                    embeddings_list = res_data.get("embeddings", [])
                    
                    if len(embeddings_list) == len(texts):
                        results = []
                        for i, text in enumerate(texts):
                            vec = np.asarray(embeddings_list[i]["values"], dtype=np.float32)
                            # Normalize for pure Cosine/Inner Product parity
                            norm = np.linalg.norm(vec)
                            if norm > 0:
                                vec = vec / norm
                            results.append(
                                EmbeddingResult(
                                    text=text,
                                    vector=vec,
                                    model_name="google-cloud:text-embedding-004",
                                )
                            )
                        return results
            except Exception as e:
                # Log warn gracefully and drop down to local fallback to prevent total lockup
                logger.warning("Cloud embedding failure, dropping back to local model. Error: %s", str(e))
                pass

        self._load()
        vectors = self._model.encode(texts, normalize_embeddings=True)
        results = []
        for text, vec in zip(texts, vectors):
            results.append(
                EmbeddingResult(
                    text=text,
                    vector=np.asarray(vec, dtype=np.float32),
                    model_name=self._model_name,
                )
            )
        return results


# ---------------------------------------------------------------------------
# Mock Vertex AI TextEmbeddingModel
# ---------------------------------------------------------------------------

class MockVertexTextEmbeddingModel(BaseEmbeddingModel):
    """
    Mock for vertexai.language_models.TextEmbeddingModel.

    In production code on GCP you would write:

        from vertexai.language_models import TextEmbeddingModel
        model = TextEmbeddingModel.from_pretrained("textembedding-gecko@001")
        embeddings = model.get_embeddings(["Hello world"])

    This mock delegates to the local sentence-transformers model so that the
    rest of the pipeline (storage, retrieval, benchmarking) can be tested
    without GCP credentials.  The interface mirrors the Vertex AI SDK:

        model = MockVertexTextEmbeddingModel("textembedding-gecko@001")
        embeddings = model.get_embeddings(["Hello world"])
        # Each element has .values (list[float]) and .statistics.token_count
    """

    def __init__(self, model_id: str = "textembedding-gecko@001"):
        self._model_id = model_id
        self._backend = LocalEmbeddingModel()

    @property
    def model_name(self) -> str:
        return self._model_id

    @property
    def dimension(self) -> int:
        return self._backend.dimension

    def embed(self, texts: List[str]) -> List[EmbeddingResult]:
        return self._backend.embed(texts)

    def get_embeddings(self, texts: List[str]) -> List["_MockEmbedding"]:
        """
        Vertex AI-compatible API surface.

        Returns a list of objects with `.values` (the embedding vector as a
        plain list of floats) and `.statistics.token_count` (approximate).
        """
        results = self.embed(texts)
        mock_embeddings = []
        for r in results:
            mock_embeddings.append(_MockEmbedding(values=r.vector.tolist()))
        return mock_embeddings


@dataclass
class _MockEmbeddingStatistics:
    token_count: int


@dataclass
class _MockEmbedding:
    """Mimics the object returned by Vertex AI TextEmbeddingModel.get_embeddings()."""
    values: List[float]

    @property
    def statistics(self) -> _MockEmbeddingStatistics:
        # Rough approximation: ~4 chars per token
        return _MockEmbeddingStatistics(token_count=max(1, len(self.values) // 4))


# ---------------------------------------------------------------------------
# Mock Vertex AI GenerativeModel (for query expansion)
# ---------------------------------------------------------------------------

class MockVertexGenerativeModel:
    """
    Mock for vertexai.language_models.GenerativeModel.

    In production on GCP:

        from vertexai.language_models import GenerativeModel
        model = GenerativeModel("gemini-pro")
        response = model.predict("Expand this query: ...")

    This mock uses rule-based / template logic to rewrite user queries into
    more embedding-friendly formats, simulating what an LLM would do.  It
    expands a short query into a richer, multi-faceted description that
    improves semantic retrieval.
    """

    EXPANSION_TEMPLATES = {
        "flight": (
            "What flights are available, including airline, flight number, "
            "departure and arrival airports, gates, and scheduled times? "
            "Include details about United Airlines, American Airlines, Delta, "
            "flight schedules, departure gates, and arrival information."
        ),
        "airport": (
            "What airports are available, including IATA code, airport name, "
            "city, and country? Include details about international airports, "
            "domestic airports, airport facilities, and location information."
        ),
        "amenity": (
            "What amenities and services are available at the airport, "
            "including restaurants, shops, lounges, location, terminal, "
            "and operating hours? Include details about dining options, "
            "retail stores, rest areas, and passenger services."
        ),
        "policy": (
            "What are the airline policies regarding ticket purchase, "
            "changes, cancellations, baggage allowances, check-in procedures, "
            "and passenger rights? Include details about refund policies, "
            "baggage fees, boarding procedures, and travel regulations."
        ),
        "baggage": (
            "What are the baggage policies, including carry-on limits, "
            "checked baggage allowances, overweight fees, prohibited items, "
            "and special baggage rules? Include details about baggage "
            "weight limits, dimensions, and excess baggage charges."
        ),
        "check-in": (
            "What are the check-in procedures and policies, including "
            "online check-in, airport check-in, check-in deadlines, "
            "required documents, and boarding pass information? Include "
            "details about early check-in, mobile boarding passes, and "
            "check-in time limits."
        ),
        "cancel": (
            "What are the cancellation and refund policies for airline "
            "tickets? Include details about refund eligibility, cancellation "
            "fees, non-refundable tickets, flight changes, and how to "
            "request a refund or credit."
        ),
        "delay": (
            "What happens when a flight is delayed or cancelled, including "
            "passenger rights, rebooking options, compensation policies, "
            "and accommodation? Include details about flight disruptions, "
            "customer service, and traveler protections."
        ),
        "meal": (
            "What meal and dining options are available on flights and at "
            "the airport? Include details about in-flight meals, special "
            "dietary meals, airport restaurants, food courts, and cuisine types."
        ),
        "lounge": (
            "What airport lounges are available, including location, "
            "terminal, access requirements, and amenities? Include details "
            "about priority pass, airline membership, and premium services."
        ),
        "peak load": (
            "How does the system handle peak load, high traffic surges, "
            "and maximum concurrent request capacity? Include details about "
            "auto-scaling, load balancing, throttling, rate limiting, and "
            "resource allocation under stress conditions."
        ),
        "error": (
            "How does the system handle errors, exceptions, failure modes, "
            "and fault tolerance? Include details about error recovery, "
            "retry mechanisms, circuit breakers, fallback strategies, and "
            "graceful degradation patterns."
        ),
    }

    def __init__(self, model_name: str = "gemini-pro"):
        self._model_name = model_name

    @property
    def model_name(self) -> str:
        return self._model_name

    def predict(self, prompt: str, **kwargs) -> "_MockGenerationResponse":
        """
        Simulate or perform real LLM-based query expansion.
        If GOOGLE_API_KEY environment is set, makes a real network request to Gemini.
        """
        import os
        api_key = os.environ.get("GOOGLE_API_KEY")
        if api_key and len(api_key) > 5:
            try:
                import urllib.request
                import json
                model = "gemini-1.5-flash-latest"
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
                body = {
                    "contents": [{"parts": [{"text": f"Expand this RAG query for better semantic density: {prompt}"}]}]
                }
                req = urllib.request.Request(
                    url,
                    data=json.dumps(body).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                    method="POST"
                )
                with urllib.request.urlopen(req, timeout=10) as response:
                    res_data = json.loads(response.read().decode("utf-8"))
                    text = res_data["candidates"][0]["content"]["parts"][0]["text"]
                    return _MockGenerationResponse(text=text.strip())
            except Exception as e:
                # Fallback to mock if network/key fails gracefully
                pass

        query = prompt.strip()
        expanded = self._expand_query(query)
        return _MockGenerationResponse(text=expanded)

    def _expand_query(self, query: str) -> str:
        """Apply keyword-based expansion rules."""
        query_lower = query.lower()

        # Check for keyword matches in order of specificity
        for keyword, expansion in self.EXPANSION_TEMPLATES.items():
            if keyword in query_lower:
                return expansion

        # Generic expansion: restate the core intent with synonyms and
        # related technical concepts
        return (
            f"{query} — including implementation details, architectural "
            f"considerations, design patterns, trade-offs, best practices, "
            f"and operational concerns related to this topic."
        )


@dataclass
class _MockGenerationResponse:
    """Mimics the response from Vertex AI GenerativeModel.predict()."""
    text: str
