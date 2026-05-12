"use client";

import { useState, useCallback, useEffect, useRef } from "react";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Separator } from "@/components/ui/separator";
import { ScrollArea } from "@/components/ui/scroll-area";
import {
  Database,
  Search,
  BarChart3,
  Play,
  Loader2,
  CheckCircle2,
  AlertCircle,
  ArrowRight,
  FileText,
  Zap,
  Brain,
  TrendingUp,
  ChevronDown,
  ChevronUp,
  Clock,
  Terminal,
  Activity,
  Key,
  Sparkles,
  Globe, Settings,
} from "lucide-react";

// Types
interface SearchResult {
  doc_id: string;
  score: number;
  text: string;
  metadata: Record<string, string>;
}

interface BenchmarkResult {
  query: string;
  expanded_query: string;
  strategy_a: {
    name: string;
    results: SearchResult[];
  };
  strategy_b: {
    name: string;
    results: SearchResult[];
  };
}

interface Document {
  doc_id: string;
  text: string;
  metadata: Record<string, string>;
}

interface TraceEvent {
  type: "trace" | "error";
  step: string;
  msg: string;
  duration?: number;
  total?: number;
}

// Streaming Fetch Implementation
async function runStreamedRagAction(
  action: string,
  params: Record<string, unknown> = {},
  onTrace: (trace: TraceEvent) => void,
  apiKey: string = ""
): Promise<any> {
  const res = await fetch("/api/rag", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ action, apiKey, ...params }),
  });

  if (!res.ok) throw new Error("Streaming request failed");

  const reader = res.body?.getReader();
  const decoder = new TextDecoder();
  let buffer = "";
  let finalResult: any = null;

  while (reader) {
    const { done, value } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });
    const lines = buffer.split("\n");
    buffer = lines.pop() || "";

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const payload = JSON.parse(trimmed);
        if (payload.type === "trace") {
          onTrace(payload);
        } else if (payload.type === "error") {
          throw new Error(payload.msg);
        } else if (payload.type === "result") {
          finalResult = payload.data;
        }
      } catch (e) {
        // Silent catch for partial lines
      }
    }
  }
  return finalResult;
}

// Optimized Score Indicator
function ScoreBar({ score, maxScore = 0.7, variant = "blue" }: { score: number; maxScore?: number, variant?: "blue" | "emerald" }) {
  const pct = Math.min((score / maxScore) * 100, 100);
  const baseColor = variant === "emerald" ? "from-emerald-500 to-teal-400" : "from-blue-500 to-indigo-400";
  const glowColor = variant === "emerald" ? "shadow-emerald-500/20" : "shadow-blue-500/20";

  return (
    <div className="flex items-center gap-3 w-full group">
      <div className="flex-1 h-1.5 bg-slate-800/50 rounded-full overflow-hidden border border-white/5">
        <div
          className={`h-full rounded-full bg-linear-to-r transition-all duration-700 ease-out ${baseColor} shadow-sm ${glowColor}`}
          style={{ width: `${pct}%` }}
        />
      </div>
      <span className="text-xs font-mono font-semibold text-slate-400 group-hover:text-slate-200 transition-colors w-12 text-right">
        {score.toFixed(4)}
      </span>
    </div>
  );
}

// Enhanced Execution Trace Timeline
function ExecutionTraceViewer({ traces, isLoading }: { traces: TraceEvent[], isLoading: boolean }) {
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [traces]);

  return (
    <Card className="h-full flex flex-col overflow-hidden border-white/8 bg-slate-950/40 backdrop-blur-xl shadow-2xl rounded-2xl ring-1 ring-white/5">
      <CardHeader className="bg-black/30 py-4 shrink-0 border-b border-white/6">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="relative">
              <Terminal className="w-4 h-4 text-cyan-400" />
              <div className="absolute inset-0 blur-md bg-cyan-400/30 animate-pulse" />
            </div>
            <CardTitle className="text-xs font-bold tracking-widest uppercase text-slate-300">Live Matrix Trace</CardTitle>
          </div>
          {isLoading && <div className="w-2 h-2 rounded-full bg-cyan-500 animate-ping" />}
        </div>
      </CardHeader>
      
      <CardContent className="flex-1 p-0 font-mono text-[11px] text-slate-400 overflow-hidden relative bg-[url('data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAiIGhlaWdodD0iMjAiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+PHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjIwIiBmaWxsPSJub25lIiAvPjxjaXJjbGUgY3g9IjEiIGN5PSIxIiByPSIxIiBmaWxsPSJyZ2JhKDI1NSwgMjU1LCAyNTUsIDAuMDMpIiAvPjwvc3ZnPg==')]">
        {traces.length === 0 ? (
          <div className="h-full flex flex-col items-center justify-center text-slate-600 gap-3">
            <Activity className="w-8 h-8 opacity-20 animate-pulse" />
            <p className="tracking-wide text-[10px] uppercase font-bold">Awaiting System Signals...</p>
          </div>
        ) : (
          <div className="absolute inset-0 overflow-y-auto p-5 space-y-4 scrollbar-thin scrollbar-thumb-slate-800" ref={scrollRef}>
            {traces.map((evt, idx) => {
              const isSlow = (evt.duration || 0) > 3.0;
              const isFinal = evt.step === 'final';
              return (
                <div key={idx} className={`relative flex gap-3 animate-in fade-in slide-in-from-bottom-1 duration-300 ${isFinal ? 'border-t border-white/10 pt-3 mt-3 text-emerald-400' : ''}`}>
                   <div className="flex flex-col items-center shrink-0 pt-1">
                     <div className={`w-1.5 h-1.5 rounded-full ring-2 ${isFinal ? 'bg-emerald-400 ring-emerald-400/30' : isSlow ? 'bg-amber-500 ring-amber-500/20' : 'bg-cyan-500/60 ring-cyan-500/10'}`} />
                     <div className="w-px flex-1 bg-white/5 mt-1.5" />
                   </div>
                   <div className="flex-1 min-w-0 bg-white/2 rounded-lg p-2 border border-white/4 hover:bg-white/4 transition-colors">
                      <div className="flex justify-between items-start mb-1">
                         <span className={`font-bold tracking-wider uppercase text-[9px] ${isSlow ? 'text-amber-400' : 'text-slate-500'}`}>
                           {evt.step}
                         </span>
                         {evt.duration !== undefined && (
                           <span className={`shrink-0 font-mono font-bold ${isSlow ? 'text-rose-400' : 'text-cyan-600/80'}`}>
                             +{evt.duration.toFixed(2)}s
                           </span>
                         )}
                      </div>
                      <p className={`${isFinal ? 'text-emerald-300' : 'text-slate-300'} leading-relaxed`}>
                        {evt.msg}
                      </p>
                   </div>
                </div>
              );
            })}
            {isLoading && (
               <div className="flex gap-3 animate-pulse mt-2 items-center">
                 <Loader2 className="w-3 h-3 text-cyan-500 animate-spin shrink-0" />
                 <span className="text-cyan-500/70 tracking-wide italic text-[10px]">Executing downstream node...</span>
               </div>
            )}
          </div>
        )}
      </CardContent>
      <div className="bg-black/40 px-5 py-3 border-t border-white/6 shrink-0 flex justify-between items-center font-mono text-[10px] text-slate-500">
          <span className="tracking-widest uppercase">Latency Compute</span>
          <span className="text-cyan-400 font-black bg-cyan-950/50 px-2 py-0.5 rounded border border-cyan-900/50">
            {traces.length > 0 ? (traces[traces.length - 1].total || 0).toFixed(2) : "0.00"}s
          </span>
      </div>
    </Card>
  );
}

// Modernized Glass Result Card
function ResultCard({
  result,
  rank,
  variant = "default",
}: {
  result: SearchResult;
  rank: number;
  variant?: "a" | "b" | "default";
}) {
  const accentColor = variant === "a" ? "from-blue-500 to-indigo-600" : "from-emerald-500 to-teal-500";
  const borderColor = variant === "a" ? "group-hover:border-blue-500/30" : "group-hover:border-emerald-500/30";

  return (
    <div className={`group relative rounded-xl bg-slate-900/50 backdrop-blur-sm border border-white/6 p-4 overflow-hidden transition-all duration-300 hover:bg-slate-900/80 hover:-translate-y-0.5 hover:shadow-lg hover:shadow-black/30 ${borderColor}`}>
      {/* Gradient accent bar */}
      <div className={`absolute inset-y-0 left-0 w-1 bg-linear-to-b ${accentColor} opacity-70 group-hover:opacity-100 transition-opacity`} />
      
      <div className="flex items-center justify-between mb-3">
        <div className="flex items-center gap-3">
          <div className="w-5 h-5 rounded bg-white/5 flex items-center justify-center border border-white/10 text-[10px] font-bold text-slate-400 group-hover:text-white transition-colors">
            #{rank}
          </div>
          <span className="text-xs font-mono text-slate-500 font-bold tracking-tight">
            {result.doc_id}
          </span>
          {result.metadata?.topic && (
            <Badge variant="outline" className="text-[9px] h-4 py-0 px-1.5 uppercase tracking-wider bg-slate-950 border-white/10 text-slate-400">
              {result.metadata.topic}
            </Badge>
          )}
        </div>
      </div>
      
      <ScoreBar score={result.score} variant={variant === "b" ? "emerald" : "blue"} />
      
      <p className="text-sm text-slate-300 leading-relaxed mt-3 line-clamp-3 group-hover:text-slate-200 transition-colors">
        {result.text}
      </p>
    </div>
  );
}

export default function RAGPipelinePage() {
  const [apiKey, setApiKey] = useState("");
  const [isIngested, setIsIngested] = useState(false);
  const [documents, setDocuments] = useState<Document[]>([]);
  const [loading, setLoading] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [traces, setTraces] = useState<TraceEvent[]>([]);

  // Search state
  const [searchQuery, setSearchQuery] = useState("What flights depart from SFO?");
  const [searchStrategy, setSearchStrategy] = useState<"raw" | "enhanced" | "both">("both");
  const [searchResultsA, setSearchResultsA] = useState<SearchResult[]>([]);
  const [searchResultsB, setSearchResultsB] = useState<SearchResult[]>([]);
  const [expandedQuery, setExpandedQuery] = useState<string>("");

  // Benchmark state
  const [benchmarkResults, setBenchmarkResults] = useState<BenchmarkResult[]>([]);
  const [expandedBenchmark, setExpandedBenchmark] = useState<number | null>(null);

  const handleTrace = useCallback((evt: TraceEvent) => {
     setTraces((prev) => [...prev, evt]);
  }, []);

  // Handler calls (kept functional identical)
  const handleIngest = useCallback(async () => {
    setLoading("ingest");
    setError(null);
    setTraces([]);
    try {
      const docsRes = await runStreamedRagAction("documents", {}, handleTrace, apiKey);
      if (docsRes) setDocuments(docsRes);
      const ingestRes = await runStreamedRagAction("ingest", {}, handleTrace, apiKey);
      if (ingestRes) setIsIngested(true);
    } catch (e: any) {
      setError(e.message || "Failed to run ingestion.");
    } finally {
      setLoading(null);
    }
  }, [handleTrace, apiKey]);

  const handleSearch = useCallback(async () => {
    if (!searchQuery.trim()) return;
    setLoading("search");
    setError(null);
    setTraces([]);
    setSearchResultsA([]);
    setSearchResultsB([]);
    setExpandedQuery("");

    try {
      if (searchStrategy === "both" || searchStrategy === "raw") {
        const resA = await runStreamedRagAction("search", { query: searchQuery, strategy: "raw", top_k: 3 }, handleTrace, apiKey);
        if (resA?.results) setSearchResultsA(resA.results);
      }

      if (searchStrategy === "both" || searchStrategy === "enhanced") {
        const resB = await runStreamedRagAction("search", { query: searchQuery, strategy: "enhanced", top_k: 3 }, handleTrace, apiKey);
        if (resB?.results) setSearchResultsB(resB.results);
        if (resB?.expanded_query) setExpandedQuery(resB.expanded_query);
      }
    } catch (e: any) {
      setError(e.message);
    } finally {
      setLoading(null);
    }
  }, [searchQuery, searchStrategy, handleTrace, apiKey]);

  const handleBenchmark = useCallback(async () => {
    setLoading("benchmark");
    setError(null);
    setTraces([]);
    setBenchmarkResults([]);
    try {
      const queries = [
        "What flights depart from SFO?",
        "What are the baggage policies?",
        "What restaurants are available at the airport?",
        "What is the check-in policy?",
        "Tell me about airports in the United States",
      ];
      const res = await runStreamedRagAction("benchmark", { queries, top_k: 3 }, handleTrace, apiKey);
      if (res) setBenchmarkResults(res);
    } catch (e: any) {
      setError(e.message);
    } finally {
      setLoading(null);
    }
  }, [handleTrace, apiKey]);

  return (
    <div className="min-h-screen bg-[#0A0C10] text-slate-100 selection:bg-indigo-500/30 flex flex-col relative overflow-x-hidden">
      {/* Elegant ambient background glows */}
      <div className="fixed top-[-20%] left-[-10%] w-[50%] h-[60%] bg-indigo-900/20 blur-[120px] rounded-full -z-10" />
      <div className="fixed bottom-[-10%] right-[-5%] w-[40%] h-[50%] bg-emerald-900/10 blur-[100px] rounded-full -z-10" />

      {/* Premium Modern Navbar */}
      <header className="border-b border-white/6 bg-slate-950/60 backdrop-blur-md sticky top-0 z-50 shadow-sm">
        <div className="max-w-[1600px] mx-auto px-6 py-4 flex items-center gap-4">
          <div className="flex items-center gap-3.5">
            <div className="relative flex items-center justify-center w-10 h-10 rounded-xl bg-linear-to-br from-indigo-500 to-purple-600 shadow-[0_0_20px_rgba(79,70,229,0.3)]">
              <Brain className="w-5 h-5 text-white" />
              <div className="absolute inset-0 rounded-xl ring-1 ring-white/30" />
            </div>
            <div>
              <h1 className="text-base font-bold tracking-wide flex items-center gap-2">
                CYMBAL AIR <span className="text-indigo-400 font-light">|</span> PROFILER
              </h1>
              <div className="text-[10px] font-bold text-slate-500 uppercase tracking-[0.2em]">
                Semantic Engine Analyzer v2.0
              </div>
            </div>
          </div>

          <div className="ml-auto flex items-center gap-4">
            {/* Futuristic Input Field */}
            <div className="hidden sm:flex items-center gap-2.5 bg-black/40 border border-white/8 pl-3.5 pr-1.5 h-9 rounded-full shadow-inner relative group hover:border-white/20 transition-all">
              <Key className={`w-3.5 h-3.5 transition-colors ${apiKey ? 'text-emerald-400' : 'text-slate-600'}`} />
              <Input 
                type="password" 
                placeholder="Enter Cloud API Key..." 
                className="h-full w-32 md:w-48 text-[11px] font-mono border-none bg-transparent focus-visible:ring-0 focus-visible:ring-offset-0 p-0 text-slate-300 placeholder:text-slate-600"
                value={apiKey}
                onChange={(e) => setApiKey(e.target.value)}
              />
              {apiKey && (
                <div className="flex items-center gap-1 bg-emerald-500/10 text-emerald-400 text-[9px] font-bold uppercase px-2 py-0.5 rounded-full border border-emerald-500/20 animate-in fade-in zoom-in-95 duration-300">
                  <Globe className="w-2.5 h-2.5" /> LIVE
                </div>
              )}
            </div>

            {isIngested ? (
              <div className="flex items-center gap-2 bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-xs font-bold px-3 py-1.5 rounded-full shadow-[0_0_10px_rgba(16,185,129,0.1)]">
                <div className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                CORE CONNECTED
              </div>
            ) : (
              <div className="flex items-center gap-2 bg-slate-800/40 border border-white/5 text-slate-400 text-xs font-bold px-3 py-1.5 rounded-full">
                <Database className="w-3.5 h-3.5 opacity-60" />
                STANDBY
              </div>
            )}
          </div>
        </div>
      </header>

      <main className="flex-1 max-w-[1600px] w-full mx-auto px-6 py-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        {/* Main Engine Layout */}
        <div className="lg:col-span-8 xl:col-span-9 space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-700">
          
          {/* STAGE 1: INGESTION */}
          <Card className="bg-slate-900/40 border-white/6 backdrop-blur-md rounded-2xl shadow-xl overflow-hidden">
            <div className="h-1 w-full bg-linear-to-r from-indigo-500 via-indigo-600 to-transparent opacity-80" />
            <CardHeader className="pb-4 pt-6">
              <div className="flex items-center gap-4">
                <div className="w-10 h-10 rounded-full bg-indigo-500/10 border border-indigo-500/30 flex items-center justify-center text-indigo-400 text-sm font-black shadow-[inset_0_0_15px_rgba(99,102,241,0.2)]">
                  01
                </div>
                <div>
                  <CardTitle className="text-lg font-bold tracking-tight text-white flex items-center gap-2">
                    Pipeline Bootstrap & Indexing
                  </CardTitle>
                  <CardDescription className="text-slate-400 text-xs uppercase tracking-wider">
                    Initialize runtime vectors & FAISS store
                  </CardDescription>
                </div>
              </div>
            </CardHeader>
            <CardContent>
              {!isIngested ? (
                <div className="bg-black/20 border border-white/4 p-6 rounded-xl flex flex-col md:flex-row md:items-center gap-6">
                  <div className="flex-1 space-y-4">
                    <p className="text-sm text-slate-300">
                      Cold-start triggers full semantic embedding of document chunks. Ensure adequate memory constraints.
                    </p>
                    <div className="flex flex-wrap gap-4">
                      <div className="flex items-center gap-2 text-xs text-slate-400 bg-white/3 px-3 py-2 rounded-lg border border-white/5">
                        <FileText className="w-3.5 h-3.5 text-indigo-400" />
                        Dataset Source: <span className="text-slate-200 font-bold">Teleport Specs</span>
                      </div>
                      <div className="flex items-center gap-2 text-xs text-slate-400 bg-white/3 px-3 py-2 rounded-lg border border-white/5">
                        <Clock className="w-3.5 h-3.5 text-indigo-400" />
                        Est. Cold Boot: <span className="text-slate-200 font-bold">~3.5s</span>
                      </div>
                    </div>
                  </div>
                  
                  <Button
                    onClick={handleIngest}
                    disabled={!!loading}
                    className="shrink-0 h-12 px-8 bg-indigo-600 hover:bg-indigo-500 text-white font-bold shadow-[0_0_20px_rgba(79,70,229,0.3)] hover:shadow-[0_0_30px_rgba(79,70,229,0.5)] transition-all border-t border-white/20 active:scale-95"
                  >
                    {loading === "ingest" ? (
                      <div className="flex items-center gap-3">
                        <Loader2 className="w-5 h-5 animate-spin" />
                        BOOTING SEQUENCE...
                      </div>
                    ) : (
                      <div className="flex items-center gap-3">
                        <Play className="w-4 h-4 fill-current" />
                        INITIALIZE ENGINE
                      </div>
                    )}
                  </Button>
                </div>
              ) : (
                <div className="space-y-4 animate-in fade-in zoom-in-95 duration-500">
                  <div className="flex items-center gap-3 text-emerald-400 font-bold text-sm bg-emerald-500/10 border border-emerald-500/20 p-3.5 rounded-xl shadow-[inset_0_0_20px_rgba(16,185,129,0.05)]">
                    <div className="bg-emerald-500 rounded-full p-1 text-slate-900"><CheckCircle2 className="w-3.5 h-3.5 stroke-[3px]" /></div>
                    <div>
                      COMMITTED INDEX SUCCESS
                      <p className="text-[10px] text-emerald-500/70 uppercase tracking-widest font-bold mt-0.5">{documents.length} Vectors Loaded In-Memory</p>
                    </div>
                  </div>
                  
                  <ScrollArea className="h-40 rounded-xl border border-white/6 bg-black/30 backdrop-blur-sm shadow-inner">
                    <div className="p-4 grid grid-cols-1 md:grid-cols-2 gap-3">
                      {documents.slice(0, 10).map((doc) => (
                        <div key={doc.doc_id} className="p-3 rounded-lg bg-white/2 border border-white/4 hover:bg-white/5 hover:border-white/8 transition-all flex items-start gap-3 group">
                          <div className="bg-white/5 p-1.5 rounded border border-white/10 text-slate-500 group-hover:text-indigo-400 transition-colors"><FileText className="w-3.5 h-3.5" /></div>
                          <div className="flex-1 min-w-0">
                            <div className="text-[10px] font-mono font-bold text-slate-500 group-hover:text-slate-300 transition-colors flex justify-between items-center">
                              {doc.doc_id}
                              {doc.metadata?.topic && <span className="text-indigo-400/60 bg-indigo-400/5 px-1 rounded uppercase tracking-widest text-[8px]">{doc.metadata.topic}</span>}
                            </div>
                            <p className="text-xs text-slate-400 line-clamp-2 mt-1 font-light leading-normal group-hover:text-slate-200 transition-colors">
                              {doc.text}
                            </p>
                          </div>
                        </div>
                      ))}
                    </div>
                  </ScrollArea>
                </div>
              )}
            </CardContent>
          </Card>

          {/* STAGE 2: WORKSPACE TABS */}
          {isIngested && (
            <Tabs defaultValue="search" className="space-y-6 animate-in slide-in-from-bottom-4 duration-500">
              <TabsList className="bg-slate-950/50 border border-white/6 p-1 inline-flex h-12 items-stretch rounded-xl backdrop-blur-md shadow-lg">
                <TabsTrigger value="search" className="px-6 rounded-lg gap-2.5 text-xs font-bold tracking-wide uppercase data-[state=active]:bg-indigo-600 data-[state=active]:text-white transition-all data-[state=active]:shadow-[0_0_20px_rgba(79,70,229,0.3)]">
                  <Search className="w-4 h-4" />
                  Semantic Query
                </TabsTrigger>
                <TabsTrigger value="benchmark" className="px-6 rounded-lg gap-2.5 text-xs font-bold tracking-wide uppercase data-[state=active]:bg-amber-600 data-[state=active]:text-white transition-all data-[state=active]:shadow-[0_0_20px_rgba(217,119,6,0.3)]">
                  <BarChart3 className="w-4 h-4" />
                  Load Assessment
                </TabsTrigger>
              </TabsList>

              {/* SEARCH ZONE */}
              <TabsContent value="search" className="space-y-6 outline-none">
                <Card className="bg-slate-900/40 border-white/6 backdrop-blur-md rounded-2xl overflow-hidden shadow-2xl">
                  <div className="h-1 w-full bg-linear-to-r from-cyan-500 via-teal-500 to-transparent opacity-80" />
                  <CardHeader className="pb-6 pt-6">
                    <div className="flex items-center gap-4">
                      <div className="w-10 h-10 rounded-full bg-teal-500/10 border border-teal-500/30 flex items-center justify-center text-teal-400 text-sm font-black shadow-[inset_0_0_15px_rgba(20,184,166,0.2)]">
                        02
                      </div>
                      <div>
                        <CardTitle className="text-lg font-bold tracking-tight text-white">Neural Retrieval Module</CardTitle>
                        <CardDescription className="text-slate-400 text-xs uppercase tracking-wider">Exec comparison matrix across strategy lanes</CardDescription>
                      </div>
                    </div>
                  </CardHeader>

                  <CardContent className="space-y-6">
                    {/* Search Input Grid */}
                    <div className="flex flex-col md:flex-row gap-4">
                      <div className="flex-1 relative group">
                        <div className="absolute inset-y-0 left-4 flex items-center pointer-events-none text-slate-500 group-focus-within:text-teal-400 transition-colors">
                          <Search className="w-5 h-5" />
                        </div>
                        <Input
                          value={searchQuery}
                          onChange={(e) => setSearchQuery(e.target.value)}
                          className="h-14 pl-12 pr-4 bg-black/40 border border-white/8 text-slate-200 text-base placeholder:text-slate-600 rounded-xl focus:bg-black/60 focus:border-teal-500/50 focus:ring-4 focus:ring-teal-500/10 transition-all font-medium"
                          placeholder="Formulate query payload..."
                          onKeyDown={(e) => e.key === "Enter" && handleSearch()}
                        />
                      </div>
                      <Select value={searchStrategy} onValueChange={(v) => setSearchStrategy(v as any)}>
                        <SelectTrigger className="w-full md:w-56 h-14 bg-black/40 border border-white/8 text-slate-300 rounded-xl text-sm uppercase font-bold tracking-wide px-4">
                          <SelectValue />
                        </SelectTrigger>
                        <SelectContent className="bg-slate-900 border-white/10 text-slate-300">
                          <SelectItem value="both" className="focus:bg-slate-800">🔬 BOTH STRATEGIES</SelectItem>
                          <SelectItem value="raw" className="focus:bg-slate-800">💠 RAW VECTOR ONLY</SelectItem>
                          <SelectItem value="enhanced" className="focus:bg-slate-800">✨ AI ENHANCED ONLY</SelectItem>
                        </SelectContent>
                      </Select>
                      <Button
                        onClick={handleSearch}
                        disabled={!!loading}
                        className="h-14 px-8 bg-teal-600 hover:bg-teal-500 text-white shadow-[0_0_25px_rgba(13,148,136,0.3)] hover:shadow-[0_0_35px_rgba(13,148,136,0.5)] border-t border-white/20 rounded-xl transition-all active:scale-95 font-black uppercase tracking-widest shrink-0"
                      >
                        {loading === "search" ? (
                          <Loader2 className="w-6 h-6 animate-spin" />
                        ) : (
                          "EXECUTE"
                        )}
                      </Button>
                    </div>

                    {(searchResultsA.length > 0 || searchResultsB.length > 0) && (
                      <div className="space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-500 mt-4">
                        
                        {/* Strategy B Expansion Bubble */}
                        {expandedQuery && (
                          <div className="relative p-5 rounded-xl bg-linear-to-br from-teal-950/40 to-slate-900/40 border border-teal-500/20 backdrop-blur-sm group overflow-hidden shadow-inner shadow-black/50">
                            <div className="absolute top-0 right-0 p-2 opacity-20 group-hover:opacity-50 transition-opacity"><Sparkles className="w-16 h-16 text-teal-400" /></div>
                            <div className="flex items-center gap-2 text-teal-400 font-bold text-[10px] uppercase tracking-widest mb-2">
                              <Zap className="w-3.5 h-3.5 fill-teal-400 shadow-teal-500 shadow-xl" />
                              Enhanced Prompt Density
                            </div>
                            <p className="text-sm text-slate-200 leading-relaxed font-medium italic relative z-10 drop-shadow-sm pl-2 border-l-2 border-teal-500/30 ml-1">
                              &quot;{expandedQuery}&quot;
                            </p>
                          </div>
                        )}

                        {/* Split Results Lane */}
                        <div className={`grid gap-6 ${searchStrategy === "both" ? "grid-cols-1 lg:grid-cols-2" : "grid-cols-1 max-w-4xl mx-auto"}`}>
                          
                          {/* Strategy A Pane */}
                          {(searchStrategy === "both" || searchStrategy === "raw") && (
                            <div className="space-y-4">
                              <div className="flex items-center justify-between bg-slate-950/50 p-3 rounded-t-xl border-x border-t border-white/6">
                                <div className="flex items-center gap-3">
                                  <div className="w-2.5 h-2.5 rounded-full bg-blue-500 ring-4 ring-blue-500/20 animate-pulse" />
                                  <span className="text-[11px] font-black tracking-widest text-slate-400 uppercase">Strategy Alpha: Raw</span>
                                </div>
                                <Badge variant="outline" className="bg-blue-500/10 text-blue-400 border-blue-500/20 text-[9px] font-mono">VEC:LOCAL</Badge>
                              </div>
                              <div className="space-y-3">
                                {searchResultsA.length > 0 ? (
                                  searchResultsA.map((r, i) => (
                                    <ResultCard key={r.doc_id} result={r} rank={i + 1} variant="a" />
                                  ))
                                ) : (
                                  <div className="h-32 bg-black/20 rounded-xl border-2 border-dashed border-white/5 flex flex-col items-center justify-center text-slate-600 text-xs font-mono uppercase tracking-wider gap-2">
                                    <div className="w-5 h-1 bg-slate-800 animate-pulse rounded-full"/>
                                    Awaiting Payload
                                  </div>
                                )}
                              </div>
                            </div>
                          )}

                          {/* Strategy B Pane */}
                          {(searchStrategy === "both" || searchStrategy === "enhanced") && (
                            <div className="space-y-4">
                              <div className="flex items-center justify-between bg-slate-950/50 p-3 rounded-t-xl border-x border-t border-white/6">
                                <div className="flex items-center gap-3">
                                  <div className="w-2.5 h-2.5 rounded-full bg-emerald-400 ring-4 ring-emerald-500/20 animate-pulse" />
                                  <span className="text-[11px] font-black tracking-widest text-slate-400 uppercase">Strategy Beta: AI++</span>
                                </div>
                                <Badge variant="outline" className="bg-emerald-500/10 text-emerald-400 border-emerald-500/20 text-[9px] font-mono">VEC:EXPANDED</Badge>
                              </div>
                              <div className="space-y-3">
                                {searchResultsB.length > 0 ? (
                                  searchResultsB.map((r, i) => (
                                    <ResultCard key={r.doc_id} result={r} rank={i + 1} variant="b" />
                                  ))
                                ) : (
                                  <div className="h-32 bg-emerald-950/10 rounded-xl border-2 border-dashed border-emerald-500/10 flex flex-col items-center justify-center text-emerald-600/40 text-xs font-mono uppercase tracking-wider gap-2">
                                    <div className="w-5 h-1 bg-emerald-900/40 animate-pulse rounded-full"/>
                                    Synthesizing
                                  </div>
                                )}
                              </div>
                            </div>
                          )}
                        </div>

                        {/* Analytical Gain Footnote */}
                        {searchResultsA.length > 0 && searchResultsB.length > 0 && (
                          <div className="p-6 rounded-2xl bg-black/40 border border-white/6 relative overflow-hidden flex flex-col md:flex-row items-center gap-6">
                            <div className="absolute top-0 right-0 text-indigo-500/5 transform translate-x-1/4 -translate-y-1/4 pointer-events-none">
                              <BarChart3 className="w-64 h-64" />
                            </div>
                            
                            <div className="flex-1 space-y-4 w-full z-10">
                              <div className="flex items-center gap-2 font-black uppercase tracking-widest text-[10px] text-slate-500">
                                <TrendingUp className="w-4 h-4" /> Gain Analysis
                              </div>
                              <div className="space-y-3">
                                <div className="flex items-center justify-between text-xs text-slate-400 font-medium">
                                  <span>Baseline Vector Confidence</span>
                                  <span className="text-blue-400 font-mono font-bold">{(searchResultsA[0].score).toFixed(4)}</span>
                                </div>
                                <div className="h-1 bg-white/5 rounded-full overflow-hidden">
                                  <div className="h-full bg-blue-500 transition-all duration-1000 ease-out" style={{ width: `${(searchResultsA[0].score / 0.7) * 100}%` }} />
                                </div>
                                <div className="flex items-center justify-between text-xs text-slate-400 font-medium pt-1">
                                  <span>Cognitive Enhanced Confidence</span>
                                  <span className="text-emerald-400 font-mono font-bold">{(searchResultsB[0].score).toFixed(4)}</span>
                                </div>
                                <div className="h-1 bg-white/5 rounded-full overflow-hidden">
                                  <div className="h-full bg-emerald-500 transition-all duration-1000 ease-out shadow-[0_0_10px_rgba(16,185,129,0.5)]" style={{ width: `${(searchResultsB[0].score / 0.7) * 100}%` }} />
                                </div>
                              </div>
                            </div>

                            <div className="shrink-0 flex flex-col items-center justify-center p-6 bg-slate-900 border border-white/10 rounded-xl w-full md:w-40 text-center shadow-2xl z-10 ring-1 ring-white/5">
                               <div className="text-[10px] font-black text-slate-500 tracking-widest uppercase mb-1">DELTA</div>
                               <div className={`text-3xl font-black tracking-tighter ${searchResultsB[0].score > searchResultsA[0].score ? 'text-emerald-400 drop-shadow-[0_0_10px_rgba(16,185,129,0.3)]' : 'text-rose-400'}`}>
                                 {searchResultsB[0].score > searchResultsA[0].score ? '+' : ''}{(((searchResultsB[0].score - searchResultsA[0].score) / searchResultsA[0].score) * 100).toFixed(1)}%
                               </div>
                            </div>
                          </div>
                        )}

                      </div>
                    )}
                  </CardContent>
                </Card>
              </TabsContent>

              {/* BENCHMARK ZONE */}
              <TabsContent value="benchmark" className="space-y-6 outline-none">
                <Card className="bg-slate-900/40 border-white/6 backdrop-blur-md rounded-2xl overflow-hidden shadow-2xl">
                  <div className="h-1 w-full bg-linear-to-r from-amber-500 via-orange-600 to-transparent opacity-80" />
                  <CardHeader className="pb-4 pt-6">
                    <div className="flex items-center gap-4">
                      <div className="w-10 h-10 rounded-full bg-amber-500/10 border border-amber-500/30 flex items-center justify-center text-amber-400 text-sm font-black shadow-[inset_0_0_15px_rgba(245,158,11,0.2)]">
                        03
                      </div>
                      <div>
                        <CardTitle className="text-lg font-bold tracking-tight text-white">High-Throughput Benchmarking</CardTitle>
                        <CardDescription className="text-slate-400 text-xs uppercase tracking-wider">Aggregate load suite analytics</CardDescription>
                      </div>
                    </div>
                  </CardHeader>
                  <CardContent>
                    {benchmarkResults.length === 0 ? (
                      <div className="flex flex-col items-center justify-center py-16 px-4 bg-black/30 rounded-xl border border-dashed border-white/10 group">
                        <div className="w-16 h-16 rounded-full bg-amber-500/10 border border-amber-500/30 flex items-center justify-center mb-6 group-hover:scale-110 transition-transform">
                          <BarChart3 className="w-8 h-8 text-amber-500" />
                        </div>
                        <h3 className="text-lg font-bold text-slate-200 mb-2">Initialize Macro Load Test</h3>
                        <p className="text-sm text-slate-400 max-w-sm text-center mb-8 leading-relaxed">
                          Runs a sequence of complex parallel requests to compute system-wide performance variances.
                        </p>
                        <Button onClick={handleBenchmark} disabled={!!loading} size="lg" className="h-14 px-10 bg-amber-600 hover:bg-amber-500 text-white font-black border-t border-white/20 shadow-[0_0_25px_rgba(217,119,6,0.3)] uppercase tracking-widest rounded-xl">
                          {loading === "benchmark" ? (
                            <div className="flex items-center gap-3"><Loader2 className="w-5 h-5 animate-spin" /> EXECUTING SUITE...</div>
                          ) : (
                            <div className="flex items-center gap-3"><Play className="w-4 h-4 fill-current" /> START BATCH LOAD</div>
                          )}
                        </Button>
                      </div>
                    ) : (
                      <div className="space-y-6 animate-in zoom-in-95 duration-500">
                        {/* Stats Matrix */}
                        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                          {[
                            {
                              label: "Strategy A Top Mean",
                              val: (benchmarkResults.reduce((a, b) => a + (b.strategy_a.results[0]?.score || 0), 0) / benchmarkResults.length).toFixed(3),
                              color: "text-blue-400 border-blue-500/20 shadow-blue-500/5 bg-blue-950/20"
                            },
                            {
                              label: "Strategy B Top Mean",
                              val: (benchmarkResults.reduce((a, b) => a + (b.strategy_b.results[0]?.score || 0), 0) / benchmarkResults.length).toFixed(3),
                              color: "text-emerald-400 border-emerald-500/20 shadow-emerald-500/5 bg-emerald-950/20"
                            },
                            {
                              label: "Net Semantic Gain",
                              val: "+" + (((benchmarkResults.reduce((a, b) => a + (b.strategy_b.results[0]?.score || 0), 0) - benchmarkResults.reduce((a, b) => a + (b.strategy_a.results[0]?.score || 0), 0)) / benchmarkResults.reduce((a, b) => a + (b.strategy_a.results[0]?.score || 0), 0)) * 100).toFixed(1) + "%",
                              color: "text-purple-400 border-purple-500/20 shadow-purple-500/5 bg-purple-950/20"
                            },
                            {
                              label: "Operations Count",
                              val: benchmarkResults.length + " Ops",
                              color: "text-slate-400 border-white/10 shadow-white/5 bg-white/5"
                            }
                          ].map((m, i) => (
                            <div key={i} className={`p-4 rounded-xl border backdrop-blur-sm flex flex-col ${m.color} shadow-lg`}>
                              <div className="text-[9px] font-black uppercase tracking-widest opacity-60 mb-1">{m.label}</div>
                              <div className="text-2xl font-black tracking-tighter">{m.val}</div>
                            </div>
                          ))}
                        </div>

                        {/* Collapsible Rows */}
                        <div className="space-y-3">
                          {benchmarkResults.map((bm, idx) => {
                            const topA = bm.strategy_a.results[0]?.score || 0;
                            const topB = bm.strategy_b.results[0]?.score || 0;
                            const imp = topA > 0 ? ((topB - topA) / topA) * 100 : 0;
                            const isOpen = expandedBenchmark === idx;
                            return (
                              <div key={idx} className={`border rounded-xl overflow-hidden transition-all duration-300 bg-white/2 ${isOpen ? 'border-amber-500/40 bg-white/4' : 'border-white/6 hover:border-white/20'}`}>
                                <button
                                  onClick={() => setExpandedBenchmark(isOpen ? null : idx)}
                                  className="w-full px-5 py-4 text-left flex items-center justify-between bg-black/20 transition-colors hover:bg-black/40"
                                >
                                  <div className="flex items-center gap-4 flex-1 min-w-0">
                                     <span className="text-[10px] font-black text-slate-500 bg-black/50 px-2 py-0.5 rounded border border-white/5 font-mono">0{idx+1}</span>
                                     <p className="text-sm font-bold truncate text-slate-200 tracking-tight">&ldquo;{bm.query}&rdquo;</p>
                                  </div>
                                  <div className="flex items-center gap-5 ml-4 shrink-0">
                                     <div className="hidden md:flex items-center gap-3 font-mono text-[10px]">
                                       <span className="text-slate-500"><span className="text-blue-400">A:</span>{topA.toFixed(3)}</span>
                                       <span className="w-px h-3 bg-white/10" />
                                       <span className="text-slate-500"><span className="text-emerald-400 font-bold">B:</span>{topB.toFixed(3)}</span>
                                     </div>
                                     <Badge className={`font-black text-[10px] h-6 px-2 border shadow-sm ${imp > 0 ? "bg-emerald-500/10 text-emerald-400 border-emerald-500/30" : "bg-rose-500/10 text-rose-400 border-rose-500/30"}`}>
                                        {imp > 0 ? "+" : ""}{imp.toFixed(1)}%
                                     </Badge>
                                     {isOpen ? <ChevronUp className="w-4 h-4 text-slate-500"/> : <ChevronDown className="w-4 h-4 text-slate-500"/>}
                                  </div>
                                </button>
                                {isOpen && (
                                  <div className="p-5 bg-black/40 border-t border-white/5 space-y-5 animate-in slide-in-from-top-2 duration-300">
                                     <div className="flex gap-3 text-xs bg-emerald-500/10 p-3 rounded-lg border border-emerald-500/20">
                                        <Zap className="w-4 h-4 fill-emerald-400 text-emerald-400 shrink-0 mt-0.5"/>
                                        <span className="text-slate-200 leading-relaxed"><strong className="text-emerald-400 uppercase tracking-wider text-[10px] mr-2">AI Variance Expansion:</strong> &ldquo;{bm.expanded_query}&rdquo;</span>
                                     </div>
                                     <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
                                        <div className="space-y-3">
                                           <div className="text-[10px] font-black text-slate-500 uppercase tracking-widest flex items-center gap-2 px-1"><div className="w-1.5 h-1.5 bg-blue-500 rounded-full"/> Alpha Top Hits</div>
                                           {bm.strategy_a.results.slice(0,2).map((r,i) => <ResultCard key={i} result={r} rank={i+1} variant="a"/>)}
                                        </div>
                                        <div className="space-y-3">
                                           <div className="text-[10px] font-black text-slate-500 uppercase tracking-widest flex items-center gap-2 px-1"><div className="w-1.5 h-1.5 bg-emerald-500 rounded-full"/> Beta Top Hits</div>
                                           {bm.strategy_b.results.slice(0,2).map((r,i) => <ResultCard key={i} result={r} rank={i+1} variant="b"/>)}
                                        </div>
                                     </div>
                                  </div>
                                )}
                              </div>
                            );
                          })}
                        </div>
                        
                        <div className="flex justify-center pt-2">
                          <Button variant="ghost" size="sm" onClick={() => setBenchmarkResults([])} className="text-slate-600 text-[10px] font-black uppercase tracking-widest hover:text-slate-200 hover:bg-white/5 h-8">Clear Benchmark Data</Button>
                        </div>
                      </div>
                    )}
                  </CardContent>
                </Card>
              </TabsContent>
            </Tabs>
          )}

          {/* Exception/Error Monitor */}
          {error && (
            <div className="p-5 rounded-xl bg-rose-950/40 border border-rose-500/30 flex items-start gap-4 shadow-2xl animate-in shake duration-500">
              <div className="bg-rose-500/20 p-2 rounded-full shrink-0"><AlertCircle className="w-5 h-5 text-rose-400" /></div>
              <div className="flex-1 min-w-0">
                <p className="text-sm font-bold text-rose-300 uppercase tracking-wider">RUNTIME EXCEPTION CAUGHT</p>
                <div className="text-xs text-rose-400/80 mt-1.5 font-mono bg-black/40 p-3 rounded-lg border border-white/5 overflow-x-auto">
                  {error}
                </div>
              </div>
            </div>
          )}

          {/* System Core Specification Card */}
          <Card className="bg-transparent border-none shadow-none">
            <CardHeader className="pb-4 px-0">
              <CardTitle className="text-xs font-black uppercase tracking-[0.3em] text-slate-600 flex items-center gap-2">
                <Settings className="w-3 h-3" /> System Topology
              </CardTitle>
            </CardHeader>
            <CardContent className="px-0">
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                {[
                  { icon: Brain, title: "Neural Encoder", desc: "Gecko Simulation + Live Gemini Cloud Upgradeable.", c: "text-indigo-400", bg: "bg-indigo-500/5 border-indigo-500/20" },
                  { icon: Database, title: "FAISS Persistence", desc: "Dense vector space configured for Inner-Product dot matching.", c: "text-cyan-400", bg: "bg-cyan-500/5 border-cyan-500/20" },
                  { icon: Zap, title: "Query Logic", desc: "Generative rewrite cycle optimizes context before vectorization.", c: "text-amber-400", bg: "bg-amber-500/5 border-amber-500/20" }
                ].map((item, i) => (
                  <div key={i} className={`p-4 rounded-xl border backdrop-blur-sm ${item.bg} flex flex-col group hover:bg-white/2 transition-all duration-500`}>
                     <div className="flex items-center gap-3 mb-2.5">
                       <div className="p-2 rounded-lg bg-black/40 border border-white/5 shadow-inner group-hover:scale-110 transition-transform"><item.icon className={`w-4 h-4 ${item.c}`} /></div>
                       <h4 className="text-[11px] font-black tracking-widest uppercase text-slate-300">{item.title}</h4>
                     </div>
                     <p className="text-xs text-slate-500 leading-relaxed group-hover:text-slate-400 transition-colors">{item.desc}</p>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </div>

        {/* STICKY SYSTEM MONITOR PANEL */}
        <aside className="lg:col-span-4 xl:col-span-3 h-full lg:h-[calc(100vh-120px)] sticky lg:top-24 flex flex-col group">
           <ExecutionTraceViewer traces={traces} isLoading={!!loading} />
        </aside>
      </main>
    </div>
  );
}
