import { NextRequest, NextResponse } from "next/server";
import { spawn } from "child_process";
import path from "path";

export const runtime = 'nodejs';

// Dynamically resolve the path on User machine
const PYTHON = "python";
const RAG_DIR = path.join(process.cwd(), "download", "teleport-rag-assessment").replace(/\\/g, "/");

const TRACE_HEADER_PY = `
import sys, os, json, time

class Tracker:
    def __init__(self):
        self.base_time = time.perf_counter()
        self.last_time = self.base_time
        self.emit("sys_start", "System initialized")
    
    def emit(self, step, msg):
        now = time.perf_counter()
        elapsed_step = now - self.last_time
        self.last_time = now
        print(json.dumps({
            "type": "trace",
            "step": step,
            "msg": msg,
            "duration": round(elapsed_step, 4),
            "total": round(now - self.base_time, 4)
        }), flush=True)

tracker = Tracker()
sys.path.insert(0, "${RAG_DIR}")
os.environ["TOKENIZERS_PARALLELISM"] = "false"
tracker.emit("load_imports", "Loading base libraries...")
`;

export async function POST(req: NextRequest) {
  try {
    const body = await req.json();
    const { action, apiKey, ...params } = body;

    let pythonScript = TRACE_HEADER_PY;

    switch (action) {
      case "health":
        pythonScript += `
tracker.emit("data_loading", "Importing Sample Documents...")
from data.sample_documents import SAMPLE_DOCUMENTS
tracker.emit("final", "Execution complete")
print(json.dumps({
  "type": "result",
  "data": {"status": "ok", "document_count": len(SAMPLE_DOCUMENTS)}
}))
`;
        break;

      case "documents":
        pythonScript += `
tracker.emit("data_loading", "Fetching Documents data structure...")
from data.sample_documents import SAMPLE_DOCUMENTS
docs = [{"doc_id": d.doc_id, "text": d.text, "metadata": d.metadata} for d in SAMPLE_DOCUMENTS]
tracker.emit("final", "Documents ready")
print(json.dumps({"type": "result", "data": docs}))
`;
        break;

      case "ingest":
        pythonScript += `
tracker.emit("imports", "Importing RAG Pipeline dependencies...")
from data.sample_documents import SAMPLE_DOCUMENTS
from src.pipeline import RAGPipeline
tracker.emit("init_pipeline", "Instantiating RAGPipeline (Initializing Models)...")
pipeline = RAGPipeline(use_vertex_mock=True)
tracker.emit("ingestion", f"Ingesting {len(SAMPLE_DOCUMENTS)} documents into vector store...")
pipeline.ingest(SAMPLE_DOCUMENTS)
tracker.emit("validation", "Validating index health...")
results = pipeline.search("peak load", strategy="raw", top_k=2)
tracker.emit("final", "Ingestion benchmark finalized.")
print(json.dumps({
    "type": "result",
    "data": {
        "status": "success",
        "document_count": pipeline.document_count,
        "sample_results": [
            {"doc_id": r.doc_id, "score": round(r.score, 4), "text": r.text[:120]}
            for r in results
        ]
    }
}))
`;
        break;

      case "search":
        const query = (params.query as string).replace(/"/g, '\\"');
        const strategy = params.strategy as string;
        const topK = params.top_k || 3;
        pythonScript += `
tracker.emit("imports", "Importing modules...")
from data.sample_documents import SAMPLE_DOCUMENTS
from src.pipeline import RAGPipeline
tracker.emit("init_pipeline", "Starting up engine components...")
pipeline = RAGPipeline(use_vertex_mock=True)
tracker.emit("ingestion", "Ingesting dataset context into memory...")
pipeline.ingest(SAMPLE_DOCUMENTS)
tracker.emit("query_processing", "Beginning search execution...")
expanded = ""
if "${strategy}" == "enhanced":
    tracker.emit("expansion", "Running AI Generative query expansion...")
    expanded = pipeline._generative_model.predict(
        "Rewrite the following query to be more descriptive and "
        "embedding-friendly for semantic search about airline travel. Add relevant terms "
        "about flights, airports, amenities, policies, baggage, and travel. Keep the original intent.\\n\\n"
        "Original query: ${query}\\n\\nExpanded query:"
    ).text.strip()
    tracker.emit("search", "Executing AI-enhanced vector search retrieval...")
else:
    tracker.emit("search", "Executing raw vector similarity search...")
results = pipeline.search("${query}", strategy="${strategy}", top_k=${topK})
tracker.emit("final", "Search operation finished.")
print(json.dumps({
    "type": "result",
    "data": {
        "query": "${query}",
        "strategy": "${strategy}",
        "expanded_query": expanded,
        "results": [
            {"doc_id": r.doc_id, "score": round(r.score, 4), "text": r.text, "metadata": r.metadata}
            for r in results
        ]
    }
}))
`;
        break;

      case "benchmark":
        const queries = params.queries as string[];
        const bkTopK = params.top_k || 3;
        const queriesJson = JSON.stringify(queries);
        pythonScript += `
tracker.emit("imports", "Loading testing suite...")
from data.sample_documents import SAMPLE_DOCUMENTS
from src.pipeline import RAGPipeline
tracker.emit("init_pipeline", "Spinning up execution engine...")
pipeline = RAGPipeline(use_vertex_mock=True)
tracker.emit("ingestion", "Bulk indexing dataset documents...")
pipeline.ingest(SAMPLE_DOCUMENTS)
queries = ${queriesJson}
tracker.emit("benchmarking", f"Commencing comparative evaluation across {len(queries)} items...")
benchmarks = pipeline.benchmark(queries, top_k=${bkTopK})
results = []
for i, bm in enumerate(benchmarks):
    tracker.emit("iteration", f"Benchmarking query {i+1}/{len(queries)}: '{bm.query[:20]}...'")
    expanded = pipeline._generative_model.predict(
        "Rewrite the following query to be more descriptive and "
        "embedding-friendly for semantic search about airline travel. Add relevant terms "
        "about flights, airports, amenities, policies, baggage, and travel. Keep the original intent.\\n\\n"
        "Original query: " + bm.query + "\\n\\nExpanded query:"
    ).text.strip()
    results.append({
        "query": bm.query,
        "expanded_query": expanded,
        "strategy_a": {
            "name": "Raw Vector Search",
            "results": [{"doc_id": r.doc_id, "score": round(r.score, 4), "text": r.text, "metadata": r.metadata} for r in bm.strategy_a_results]
        },
        "strategy_b": {
            "name": "AI-Enhanced Retrieval",
            "results": [{"doc_id": r.doc_id, "score": round(r.score, 4), "text": r.text, "metadata": r.metadata} for r in bm.strategy_b_results]
        }
    })
tracker.emit("final", "Completed comparative assessment.")
print(json.dumps({"type": "result", "data": results}))
`;
        break;

      default:
        return NextResponse.json({ error: "Invalid action" }, { status: 400 });
    }

    // Use transform stream to funnel node child stdout to ReadableStream
    const encoder = new TextEncoder();
    const customReadable = new ReadableStream({
      start(controller) {
        const child = spawn(PYTHON, ["-u", "-c", pythonScript], {
          env: {
            ...process.env,
            GOOGLE_API_KEY: apiKey || process.env.GOOGLE_API_KEY,
          }
        });

        let buffer = '';
        child.stdout.on("data", (data) => {
          const chunk = data.toString();
          buffer += chunk;
          const lines = buffer.split("\n");
          buffer = lines.pop() || '';
          for (const line of lines) {
            if (line.trim()) {
                controller.enqueue(encoder.encode(line.trim() + "\n"));
            }
          }
        });

        child.stderr.on("data", (data) => {
          const errorMsg = { type: "error", msg: data.toString() };
          controller.enqueue(encoder.encode(JSON.stringify(errorMsg) + "\n"));
        });

        child.on("close", (code) => {
          if (buffer.trim()) {
            controller.enqueue(encoder.encode(buffer.trim() + "\n"));
          }
          controller.close();
        });

        child.on("error", (err) => {
            const errorMsg = { type: "error", msg: err.message };
            controller.enqueue(encoder.encode(JSON.stringify(errorMsg) + "\n"));
            controller.close();
        })
      },
    });

    return new Response(customReadable, {
      headers: {
        "Content-Type": "text/event-stream",
        "Cache-Control": "no-cache, no-transform",
        "Connection": "keep-alive",
      },
    });

  } catch (error: any) {
    return NextResponse.json(
      { status: "error", message: error.message || "Unknown error" },
      { status: 500 }
    );
  }
}

