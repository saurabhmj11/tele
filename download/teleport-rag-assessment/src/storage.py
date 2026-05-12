"""
Vector Storage Module - FAISS-based vector store for embedding persistence.

This module provides a lightweight local vector store backed by FAISS.
It supports:
1. Ingestion: Adding documents with their embedding vectors.
2. Search: Top-K nearest neighbor retrieval using cosine similarity.
3. Persistence: Save/load the index and metadata to/from disk.
"""

from __future__ import annotations

import json
import logging
import os
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

import numpy as np

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Data structures
# ---------------------------------------------------------------------------

@dataclass
class Document:
    """A chunk of text with optional metadata."""
    text: str
    doc_id: str
    metadata: Dict = field(default_factory=dict)


@dataclass
class SearchResult:
    """A single retrieval result with relevance score."""
    doc_id: str
    text: str
    score: float
    metadata: Dict = field(default_factory=dict)


# ---------------------------------------------------------------------------
# FAISS Vector Store
# ---------------------------------------------------------------------------

class FAISSVectorStore:
    """
    A FAISS-backed vector store for semantic search.

    Features:
      - Cosine similarity search (vectors are L2-normalized before indexing,
        so inner-product = cosine similarity).
      - Metadata storage alongside vectors.
      - Save/load to disk for persistence.
    """

    def __init__(self, dimension: int):
        """
        Args:
            dimension: Dimensionality of the embedding vectors.
        """
        self.dimension = dimension
        self._index = None
        self._documents: List[Document] = []
        self._id_to_idx: Dict[str, int] = {}

    # ----- Index initialization -----

    def _ensure_index(self):
        """Lazily create the FAISS index on first use."""
        if self._index is None:
            import faiss
            # Using IndexFlatIP (inner product) with normalized vectors
            # gives cosine similarity scores.
            self._index = faiss.IndexFlatIP(self.dimension)
            logger.info("Created FAISS IndexFlatIP with dimension %d", self.dimension)

    # ----- Ingestion -----

    def add_documents(
        self,
        documents: List[Document],
        vectors: np.ndarray,
    ):
        """
        Add documents and their pre-computed embedding vectors to the store.

        Args:
            documents: List of Document objects.
            vectors: NumPy array of shape (n_docs, dimension) with L2-normalized
                     embedding vectors.
        """
        self._ensure_index()
        assert len(documents) == vectors.shape[0], (
            f"Number of documents ({len(documents)}) does not match "
            f"number of vectors ({vectors.shape[0]})"
        )
        assert vectors.shape[1] == self.dimension, (
            f"Vector dimension {vectors.shape[1]} != store dimension {self.dimension}"
        )

        start_idx = len(self._documents)
        for i, doc in enumerate(documents):
            idx = start_idx + i
            self._documents.append(doc)
            self._id_to_idx[doc.doc_id] = idx

        # FAISS search expects float32
        self._index.add(vectors.astype(np.float32))
        logger.info("Added %d documents to FAISS index (total: %d)",
                     len(documents), len(self._documents))

    # ----- Search -----

    def search(
        self,
        query_vector: np.ndarray,
        top_k: int = 3,
    ) -> List[SearchResult]:
        """
        Perform a nearest-neighbor search using cosine similarity.

        Args:
            query_vector: L2-normalized query embedding of shape (dimension,).
            top_k: Number of results to return.

        Returns:
            List of SearchResult objects sorted by descending similarity score.
        """
        self._ensure_index()

        if len(self._documents) == 0:
            return []

        # Reshape for FAISS: expects (1, dimension)
        query = query_vector.astype(np.float32).reshape(1, -1)

        # FAISS returns distances and indices
        distances, indices = self._index.search(query, min(top_k, len(self._documents)))

        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx == -1:
                # FAISS returns -1 when there are fewer results than top_k
                continue
            doc = self._documents[idx]
            results.append(
                SearchResult(
                    doc_id=doc.doc_id,
                    text=doc.text,
                    score=float(dist),  # Inner product = cosine sim for normalized vectors
                    metadata=doc.metadata,
                )
            )
        return results

    # ----- Persistence -----

    def save(self, directory: str):
        """Save the FAISS index and document metadata to disk."""
        import faiss

        os.makedirs(directory, exist_ok=True)

        # Save FAISS index
        index_path = os.path.join(directory, "index.faiss")
        faiss.write_index(self._index, index_path)

        # Save documents metadata
        docs_path = os.path.join(directory, "documents.json")
        docs_data = [
            {"doc_id": d.doc_id, "text": d.text, "metadata": d.metadata}
            for d in self._documents
        ]
        with open(docs_path, "w", encoding="utf-8") as f:
            json.dump(docs_data, f, indent=2, ensure_ascii=False)

        logger.info("Saved vector store to %s (%d documents)", directory, len(self._documents))

    @classmethod
    def load(cls, directory: str) -> "FAISSVectorStore":
        """Load a FAISSVectorStore from disk."""
        import faiss

        # Load documents to determine dimension
        docs_path = os.path.join(directory, "documents.json")
        with open(docs_path, "r", encoding="utf-8") as f:
            docs_data = json.load(f)

        # Load FAISS index
        index_path = os.path.join(directory, "index.faiss")
        index = faiss.read_index(index_path)
        dimension = index.d

        store = cls(dimension=dimension)
        store._index = index
        store._documents = [
            Document(doc_id=d["doc_id"], text=d["text"], metadata=d.get("metadata", {}))
            for d in docs_data
        ]
        store._id_to_idx = {d.doc_id: i for i, d in enumerate(store._documents)}

        logger.info("Loaded vector store from %s (%d documents)", directory, len(store._documents))
        return store

    # ----- Utility -----

    @property
    def document_count(self) -> int:
        """Return the number of documents in the store."""
        return len(self._documents)

    def get_document(self, doc_id: str) -> Optional[Document]:
        """Retrieve a document by its ID."""
        idx = self._id_to_idx.get(doc_id)
        if idx is not None:
            return self._documents[idx]
        return None
