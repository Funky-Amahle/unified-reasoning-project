# 🏗️ ResearchMind — System Architecture
**Multi-Agent Research Assistant | Agents League 2026**

---

## 1. High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                               │
│                    (Streamlit Web App)                              │
│         [ Query Input ] ──────► [ Research Report Output ]         │
└──────────────────────────┬──────────────────────────────────────────┘
                           │ REST API
                           ▼
┌─────────────────────────────────────────────────────────────────────┐
│                   ORCHESTRATOR AGENT                                │
│              (Microsoft Foundry Agent Service)                      │
│                                                                     │
│  • Receives user query                                              │
│  • Plans multi-step execution                                       │
│  • Dispatches to specialized agents                                 │
│  • Aggregates final output                                          │
│  • Manages state & memory across steps                              │
└──┬──────────┬──────────┬──────────┬──────────┬─────────────────────┘
   │          │          │          │          │
   ▼          ▼          ▼          ▼          ▼
┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐
│Query │  │Search│  │Reader│  │Synth.│  │Citat.│  │Critic│
│Agent │  │Agent │  │Agent │  │Agent │  │Agent │  │Agent │
└──┬───┘  └──┬───┘  └──┬───┘  └──┬───┘  └──┬───┘  └──┬───┘
   │          │          │          │          │          │
   ▼          ▼          ▼          ▼          ▼          ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    FOUNDRY IQ LAYER                                 │
│         Knowledge Grounding · Memory · Tool Registry                │
└─────────────────────────────────────────────────────────────────────┘
                           │
          ┌────────────────┼────────────────┐
          ▼                ▼                ▼
   ┌─────────────┐  ┌──────────────┐  ┌──────────────┐
   │ Bing Search │  │ Azure Doc    │  │ Azure Content│
   │ API (MCP)   │  │ Intelligence │  │ Safety       │
   └─────────────┘  └──────────────┘  └──────────────┘
```

---

## 2. Agent Specifications

### 2.1 Orchestrator Agent
```
Role        : Coordinator / Dispatcher
Pattern     : Coordinator-Dispatcher (Google Multi-Agent Pattern)
Model       : GPT-4.1 (Azure AI Foundry)
Hosted on   : Microsoft Foundry Agent Service

Responsibilities:
  - Parse user intent from natural language query
  - Generate execution plan (which agents, in what order)
  - Dispatch tasks to specialized sub-agents
  - Collect and merge outputs
  - Handle retries and fallbacks
  - Return final structured report

Input  : { query: string, options: ResearchOptions }
Output : { report: ResearchReport, metadata: ExecutionMetadata }
```

### 2.2 Query Agent
```
Role        : Query Reformulation & Expansion
Pattern     : Sequential (first in pipeline)
Model       : GPT-4.1-mini

Responsibilities:
  - Detect query intent (factual / comparative / exploratory)
  - Expand single query into 3-5 optimized search queries
  - Add temporal context (e.g., "2026", "latest")
  - Remove ambiguity and add domain-specific keywords

Input  : { raw_query: string }
Output : { queries: string[], intent: QueryIntent, domain: string }
```

### 2.3 Search Agent
```
Role        : Web Information Retrieval
Pattern     : Parallel Fan-out / Gather
Tool        : Bing Search API via Model Context Protocol (MCP)

Responsibilities:
  - Execute 3-5 search queries in parallel
  - Filter results by recency and authority
  - Return top 8-10 URLs with snippets
  - Deduplicate overlapping sources

Input  : { queries: string[], max_results: int }
Output : { results: SearchResult[], sources: SourceMetadata[] }
```

### 2.4 Reader Agent
```
Role        : Content Extraction & Cleaning
Pattern     : Parallel processing per URL
Tool        : Azure Document Intelligence

Responsibilities:
  - Fetch and parse full content from each URL
  - Extract relevant sections (skip nav, ads, footers)
  - Chunk content into manageable segments
  - Preserve source attribution per chunk

Input  : { urls: string[], query_context: string }
Output : { chunks: ContentChunk[], extraction_metadata: dict }
```

### 2.5 Synthesis Agent
```
Role        : Multi-Source Summarization
Pattern     : Generator (paired with Critic)
Model       : GPT-4.1

Responsibilities:
  - Read all extracted content chunks
  - Identify key themes and consensus findings
  - Resolve contradictions across sources
  - Generate structured summary with sections
  - Tag each claim with its source reference

Input  : { chunks: ContentChunk[], query: string, format: OutputFormat }
Output : { summary: StructuredSummary, claim_sources: ClaimSourceMap }
```

### 2.6 Citation Agent
```
Role        : Reference Formatting & Validation
Pattern     : Sequential (post-synthesis)
Model       : GPT-4.1-mini

Responsibilities:
  - Format all sources in requested citation style
  - Validate URL accessibility and metadata
  - Generate in-text citation markers
  - Build bibliography / references section

Input  : { sources: SourceMetadata[], style: "APA"|"MLA"|"Chicago" }
Output : { citations: Citation[], bibliography: string }
```

### 2.7 Critic Agent
```
Role        : Output Validation & Quality Assurance
Pattern     : Critic (paired with Synthesis Agent)
Model       : GPT-4.1

Responsibilities:
  - Cross-check each claim against source chunks
  - Flag potentially hallucinated statements
  - Assign confidence scores (High / Medium / Low)
  - Request re-synthesis if quality threshold not met
  - Apply Azure Content Safety checks

Input  : { summary: StructuredSummary, chunks: ContentChunk[] }
Output : { validated_report: ResearchReport, confidence_scores: dict,
           flags: HallucinationFlag[] }
```

---

## 3. Data Flow

```
Step 1: User submits query
        "What are the latest AI agent frameworks in 2026?"
                │
                ▼
Step 2: Query Agent expands
        → "AI agent frameworks comparison 2026"
        → "Microsoft Foundry vs LangGraph vs AutoGen 2026"
        → "best multi-agent orchestration tools June 2026"
                │
                ▼
Step 3: Search Agent (parallel)
        → Bing Search × 3 queries simultaneously
        → Returns 10 URLs with snippets
                │
                ▼
Step 4: Reader Agent (parallel)
        → Fetches full content from top 8 URLs
        → Extracts & chunks relevant sections
                │
                ▼
Step 5: Synthesis Agent
        → Reads all 8 sources
        → Identifies: Microsoft Foundry, LangGraph, AutoGen, CrewAI
        → Generates structured summary with tagged claims
                │
                ▼
Step 6: Citation Agent
        → Formats 8 sources in APA style
        → Adds in-text markers [1], [2], etc.
                │
                ▼
Step 7: Critic Agent
        → Validates each claim against source text
        → Scores: 6 High, 2 Medium, 0 Low confidence
        → No hallucination flags raised
                │
                ▼
Step 8: Final Report delivered to user
        → Structured Markdown with sections
        → Confidence indicators per claim
        → Full bibliography
```

---

## 4. Microsoft IQ Integration

### Foundry IQ
```
Purpose : Knowledge grounding for domain-specific queries
Usage   :
  - Connect custom knowledge bases (e.g., academic papers, internal docs)
  - Ground agent responses in verified organizational knowledge
  - Reduce hallucination by anchoring to trusted sources
  - Enable semantic search across knowledge base

Integration Point: Synthesis Agent queries Foundry IQ before
                   generating summary to cross-reference findings
```

### Foundry Agent Service
```
Purpose : Host, orchestrate, and govern all agents
Features used:
  - Multi-agent workflow management
  - Built-in state management across pipeline steps
  - Observability: traces, logs, performance metrics
  - Microsoft Entra Agent ID for secure identity
  - Scaling and governance controls
```

### Model Context Protocol (MCP)
```
Purpose : Secure tool integration
Tools connected via MCP:
  - Bing Search API (web retrieval)
  - Azure Document Intelligence (content extraction)
  - Azure Content Safety (output validation)
```

---

## 5. Technology Stack

```
┌─────────────────────────────────────────────────────┐
│  PRESENTATION LAYER                                 │
│  Streamlit 1.35+ · Python 3.11+                    │
├─────────────────────────────────────────────────────┤
│  AGENT LAYER                                        │
│  Microsoft Foundry Agent Service                    │
│  Azure AI Foundry Python SDK                        │
│  GPT-4.1 / GPT-4.1-mini (Azure OpenAI)             │
├─────────────────────────────────────────────────────┤
│  INTELLIGENCE LAYER                                 │
│  Foundry IQ (knowledge grounding)                   │
│  Azure AI Search (vector search)                    │
├─────────────────────────────────────────────────────┤
│  TOOL LAYER                                         │
│  Bing Search API · Azure Document Intelligence      │
│  Azure Content Safety · MCP Connectors              │
├─────────────────────────────────────────────────────┤
│  INFRASTRUCTURE LAYER                               │
│  Azure Resource Group · Microsoft Entra Agent ID    │
│  Azure Monitor · Application Insights               │
└─────────────────────────────────────────────────────┘
```

---

## 6. Security & Safety

| Concern | Mitigation |
|---|---|
| **Prompt Injection** | Input sanitization in Query Agent; Foundry guardrails |
| **Hallucination** | Critic Agent cross-checks all claims against source text |
| **Unsafe Content** | Azure Content Safety API on all outputs |
| **Data Privacy** | No user queries stored; session-scoped memory only |
| **API Key Security** | Azure Key Vault for all secrets; no hardcoded credentials |
| **Agent Identity** | Microsoft Entra Agent ID for each agent |

---

## 7. Observability

```
Foundry Observability Dashboard
├── Execution Traces     → Full pipeline trace per query
├── Agent Performance    → Latency per agent, token usage
├── Error Rates          → Failed searches, extraction errors
├── Confidence Metrics   → Average confidence score per session
└── Cost Tracking        → Token consumption per agent
```

---

## 8. Scalability Considerations

- **Horizontal scaling**: Foundry Agent Service auto-scales hosted agents
- **Parallel execution**: Search and Reader agents run concurrently
- **Caching**: Repeated queries cached at Search Agent level (TTL: 1 hour)
- **Rate limiting**: Exponential backoff on Bing Search API calls
- **Chunking strategy**: Large documents split into 512-token chunks with overlap