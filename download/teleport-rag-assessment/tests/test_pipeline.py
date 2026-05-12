import pytest
import sys
import os
from unittest.mock import MagicMock

# Add absolute src folder into python context
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.pipeline import RAGPipeline
from src.storage import Document

@pytest.fixture
def sample_docs():
    return [
        Document(doc_id="T1", text="The cat sat on the mat.", metadata={"cat": "yes"}),
        Document(doc_id="T2", text="Dogs are known to chase cats.", metadata={"cat": "yes"}),
        Document(doc_id="T3", text="Baggage fees may apply to overhead carry-on items.", metadata={"policy": "true"})
    ]

def test_pipeline_ingest_and_search(sample_docs):
    # Test initialization in local simulation mode
    pipeline = RAGPipeline(use_vertex_mock=True)
    pipeline.ingest(sample_docs)
    
    assert pipeline.document_count == 3
    
    # Verify simple match
    results = pipeline.search("cat", strategy="raw", top_k=2)
    assert len(results) > 0
    # Ensure top result mentions cat
    assert "cat" in results[0].text.lower()

def test_query_expansion_strategy(sample_docs):
    pipeline = RAGPipeline(use_vertex_mock=True)
    pipeline.ingest(sample_docs)
    
    # Run Enhanced Strategy
    results = pipeline.search("Tell me about luggage", strategy="enhanced", top_k=1)
    assert len(results) == 1
    
    # We expanded query should successfully map luggage to baggage text contextually
    assert "baggage" in results[0].text.lower()

def test_pipeline_benchmark_schema(sample_docs):
    pipeline = RAGPipeline(use_vertex_mock=True)
    pipeline.ingest(sample_docs)
    
    benchmarks = pipeline.benchmark(["What's the policy?"], top_k=2)
    assert len(benchmarks) == 1
    
    record = benchmarks[0]
    assert record.query == "What's the policy?"
    assert len(record.strategy_a_results) > 0
    assert len(record.strategy_b_results) > 0
    assert hasattr(record, 'strategy_a_results')

def test_vertex_sdk_mock_mechanism():
    # Ensure our injection mechanism works natively
    from src.embeddings import LocalEmbeddingModel
    model = LocalEmbeddingModel()
    
    out = model.embed(["Hello world"])
    assert len(out) == 1
    assert len(out[0].vector) > 0 # Vector returned
