# 🌌 Cymbal Air Profiler: Semantic Engine Analyzer

A state-of-the-art React dashboard designed to monitor, analyze, and benchmark Retrieval-Augmented Generation (RAG) pipelines in real-time. Built with Next.js 15+, Tailwind CSS v4, and direct streaming Python bindings.

![UI Banner](https://raw.githubusercontent.com/nextui-org/nextui/main/apps/docs/public/nextui-banner.jpeg) *(Example illustrative graphic placeholder)*

## 🚀 Core Features

- **Real-time Trace Monitoring**: Experience cyber-matrix style runtime telemetry. Watch each stage of embedding, vectorized computation, and retrieval stream dynamically into your view.
- **Dual-Strategy Comparison Matrix**: Live load queries in both standard `Raw Vector` and premium `AI-Enhanced` modes side-by-side.
- **Dynamic Live Upgrading**: Paste an optional Google API key to instantaneously upgrade the pipeline from local CPU embeddings to real cloud-native **text-embedding-004** and **Gemini 1.5 Flash**.
- **Premium UI Aesthetics**: Dark-mode carbon theme, glassmorphic floating panes, nested glowing radial states, and ultra-fluid CSS micro-interactions.
- **Load Suite Benchmarking**: Orchestrate bulk simulation testing to measure systemic semantic delta improvements with auto-calculated vector confidence metrics.

## 🛠 Architecture

### 1. Frontend Stack

- **Framework**: Next.js 15 (App Router)
- **Styling**: Vanilla Tailwind CSS v4
- **Icons**: Lucide React
- **Components**: Radix UI / Shadcn (Heavily Customized)
- **Client-Side Runtime**: Real-time ReadableStream handler for consuming chunked JSON payloads from the Python backend.

### 2. Python Backend Engine

Nested at `./download/teleport-rag-assessment`, orchestrating:

- **FAISS** (Inner-Product normalized cosine similarity engine)
- **Sentence-Transformers** (Local MiniLM encoder)
- **Dynamic REST Adapter** (Fails over to Google Cloud REST when Key present)

## 🏁 Quick Start

### Requirements

1. **Node.js** 18.18+
2. **Python** 3.9+

### Setup

```bash
# 1. Install UI Dependencies
npm install

# 2. Install RAG Engine Dependencies
cd download/teleport-rag-assessment
pip install -r requirements.txt
cd ../../

# 3. Start Development Server
npm run dev
```

Access the terminal link at `http://localhost:3000`.

## 🔑 Live Cloud Integration

To experience full performance gains, paste a Google API Key into the navbar input field. This bypasses local mock latency and automatically reroutes the engine to:

- **Queries**: Generative rewrites via `gemini-1.5-flash`
- **Embeddings**: Transmits to `text-embedding-004` with forced 384-dim truncation clamping.

## 🧪 Quality Assurance

Run native pytest assertions directly on the compute engine:

```bash
cd download/teleport-rag-assessment
pytest tests/ -v
```

---
Designed with excellence for Google Advanced Agentic Coding Assessment. All systems Nominal.
