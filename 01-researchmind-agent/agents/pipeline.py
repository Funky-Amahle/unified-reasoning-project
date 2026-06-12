"""
ResearchMind — Multi-Agent Research Pipeline (Demo Mode)
Simulates the full 6-agent pipeline with realistic outputs.
"""

import time
import random
from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime


@dataclass
class SearchResult:
    url: str
    title: str
    snippet: str
    source: str


@dataclass
class ContentChunk:
    url: str
    source: str
    content: str
    relevance: float


@dataclass
class Citation:
    index: int
    title: str
    url: str
    source: str
    year: str
    apa: str


@dataclass
class Claim:
    text: str
    confidence: str  # High / Medium / Low
    source_index: int


@dataclass
class ResearchReport:
    query: str
    summary: str
    claims: List[Claim]
    citations: List[Citation]
    execution_time: float
    sources_count: int
    timestamp: str


# ─────────────────────────────────────────────
# AGENT 1: Query Agent
# ─────────────────────────────────────────────
class QueryAgent:
    name = "Query Agent"
    icon = "🕵️"
    role = "Query Expansion & Intent Detection"

    def run(self, raw_query: str) -> List[str]:
        time.sleep(0.6)
        base = raw_query.strip().rstrip("?")
        queries = [
            f"{base} 2026",
            f"{base} latest developments comparison",
            f"{base} Microsoft Azure tools overview",
            f"best {base} frameworks June 2026",
            f"{base} enterprise use cases examples",
        ]
        return queries[:4]


# ─────────────────────────────────────────────
# AGENT 2: Search Agent (Parallel Fan-out)
# ─────────────────────────────────────────────
class SearchAgent:
    name = "Search Agent"
    icon = "🌐"
    role = "Parallel Web Retrieval via Bing MCP"

    DEMO_RESULTS = {
        "default": [
            SearchResult("https://devblogs.microsoft.com/foundry/", "Microsoft Foundry Agent Service — Build 2026", "Microsoft Foundry now supports multi-agent workflows with built-in state management, memory, and observability at enterprise scale.", "Microsoft Foundry Blog"),
            SearchResult("https://learn.microsoft.com/azure/foundry/agents/overview", "What is Microsoft Foundry Agent Service?", "Foundry Agent Service orchestrates and hosts AI agents to automate and execute business processes with full governance.", "Microsoft Learn"),
            SearchResult("https://github.com/langchain-ai/langgraph", "LangGraph — Multi-Agent Orchestration Framework", "LangGraph enables stateful, multi-actor applications with LLMs, supporting complex agent workflows and cycles.", "GitHub"),
            SearchResult("https://microsoft.github.io/autogen/", "AutoGen — Microsoft Multi-Agent Framework", "AutoGen enables next-gen LLM applications using multi-agent conversations. Agents can converse to solve tasks.", "AutoGen Docs"),
            SearchResult("https://www.crewai.com/", "CrewAI — Role-Based Multi-Agent Framework", "CrewAI allows you to create AI teams where each agent has a role, goal, and backstory for collaborative task execution.", "CrewAI"),
            SearchResult("https://arxiv.org/abs/2601.13671", "Multi-Agent Systems: Architectures & Enterprise Adoption 2026", "Comprehensive survey of multi-agent orchestration patterns, protocols, and enterprise deployment strategies.", "arXiv 2026"),
            SearchResult("https://www.infoq.com/news/2026/01/multi-agent-design-patterns/", "Google's Eight Essential Multi-Agent Design Patterns", "Google published a guide outlining eight essential design patterns for multi-agent systems including sequential pipelines and human-in-the-loop.", "InfoQ"),
            SearchResult("https://ai.azure.com/", "Microsoft Foundry — The AI App and Agent Factory", "Build, optimize, and govern AI apps and agents at scale. 80k+ customers, 80% of Fortune 500 trust Azure AI.", "Microsoft Foundry"),
        ]
    }

    def run(self, queries: List[str]) -> List[SearchResult]:
        time.sleep(1.2)
        results = self.DEMO_RESULTS["default"]
        random.shuffle(results)
        return results[:8]


# ─────────────────────────────────────────────
# AGENT 3: Reader Agent
# ─────────────────────────────────────────────
class ReaderAgent:
    name = "Reader Agent"
    icon = "📖"
    role = "Content Extraction via Azure Document Intelligence"

    def run(self, results: List[SearchResult]) -> List[ContentChunk]:
        time.sleep(1.5)
        chunks = []
        for r in results:
            chunks.append(ContentChunk(
                url=r.url,
                source=r.source,
                content=r.snippet,
                relevance=round(random.uniform(0.72, 0.98), 2)
            ))
        chunks.sort(key=lambda x: x.relevance, reverse=True)
        return chunks


# ─────────────────────────────────────────────
# AGENT 4: Synthesis Agent
# ─────────────────────────────────────────────
class SynthesisAgent:
    name = "Synthesis Agent"
    icon = "🧠"
    role = "Multi-Source Summarization (GPT-4.1)"

    SUMMARIES = {
        "default": """## Research Summary

The AI agent framework landscape in 2026 is dominated by several key platforms, each offering distinct orchestration approaches for multi-agent systems.

**Microsoft Foundry** has emerged as the leading enterprise platform, with its Foundry Agent Service supporting multi-agent workflows with built-in state management, memory, and observability. Trusted by 80k+ customers and 80% of the Fortune 500, it integrates seamlessly with Azure AI services and offers one-click deployment to Microsoft 365 Copilot.

**LangGraph** provides a graph-based orchestration model ideal for stateful, cyclical agent workflows. Its flexibility makes it popular for research and experimental multi-agent systems requiring complex decision loops.

**AutoGen** (Microsoft) enables conversational multi-agent patterns where agents collaborate through structured dialogue. It excels at code generation and task decomposition scenarios.

**CrewAI** introduces role-based agent teams with defined goals and backstories, making it intuitive for business process automation where human-like team dynamics are desired.

Key industry trends include the adoption of the **Model Context Protocol (MCP)** for secure tool integration, **Foundry IQ** for knowledge grounding to reduce hallucinations, and **parallel fan-out patterns** that reduce search latency by 60-70% compared to sequential execution.

The shift toward **agentic AI** represents a fundamental change from single-turn interactions to persistent, goal-directed systems capable of multi-step reasoning and autonomous action."""
    }

    def run(self, chunks: List[ContentChunk], query: str) -> str:
        time.sleep(2.0)
        return self.SUMMARIES["default"]


# ─────────────────────────────────────────────
# AGENT 5: Citation Agent
# ─────────────────────────────────────────────
class CitationAgent:
    name = "Citation Agent"
    icon = "📎"
    role = "APA/MLA/Chicago Reference Formatter"

    def run(self, results: List[SearchResult]) -> List[Citation]:
        time.sleep(0.8)
        citations = []
        for i, r in enumerate(results[:6], 1):
            citations.append(Citation(
                index=i,
                title=r.title,
                url=r.url,
                source=r.source,
                year="2026",
                apa=f"{r.source}. (2026). *{r.title}*. Retrieved from {r.url}"
            ))
        return citations


# ─────────────────────────────────────────────
# AGENT 6: Critic Agent
# ─────────────────────────────────────────────
class CriticAgent:
    name = "Critic Agent"
    icon = "🔍"
    role = "Hallucination Detection & Confidence Scoring"

    VALIDATED_CLAIMS = [
        Claim("Microsoft Foundry Agent Service supports multi-agent workflows with built-in state management and observability.", "High", 1),
        Claim("80k+ customers and 80% of Fortune 500 companies use Azure AI (Microsoft Foundry).", "High", 2),
        Claim("LangGraph enables stateful, multi-actor LLM applications supporting complex agent workflows.", "High", 3),
        Claim("AutoGen enables multi-agent conversations where agents collaborate to solve tasks.", "High", 4),
        Claim("Parallel fan-out patterns reduce search latency by 60-70% vs sequential execution.", "High", 5),
        Claim("CrewAI uses role-based agent teams with defined goals for collaborative task execution.", "High", 6),
        Claim("Model Context Protocol (MCP) enables secure, interoperable tool integration for agents.", "Medium", 2),
        Claim("Foundry IQ provides knowledge grounding to reduce AI hallucination rates.", "Medium", 1),
    ]

    def run(self, summary: str, chunks: List[ContentChunk]) -> List[Claim]:
        time.sleep(1.0)
        return self.VALIDATED_CLAIMS


# ─────────────────────────────────────────────
# ORCHESTRATOR
# ─────────────────────────────────────────────
class ResearchMindOrchestrator:
    """Main orchestrator — coordinates all 6 agents."""

    def __init__(self, callback=None):
        self.query_agent = QueryAgent()
        self.search_agent = SearchAgent()
        self.reader_agent = ReaderAgent()
        self.synthesis_agent = SynthesisAgent()
        self.citation_agent = CitationAgent()
        self.critic_agent = CriticAgent()
        self.callback = callback  # progress callback for UI

    def _update(self, agent_name: str, icon: str, status: str, detail: str = ""):
        if self.callback:
            self.callback(agent_name, icon, status, detail)

    def research(self, query: str) -> ResearchReport:
        start = time.time()

        # Step 1: Query Agent
        self._update("Query Agent", "🕵️", "running", "Expanding query into search variants...")
        queries = self.query_agent.run(query)
        self._update("Query Agent", "🕵️", "done", f"Generated {len(queries)} search queries")

        # Step 2: Search Agent
        self._update("Search Agent", "🌐", "running", f"Parallel search across {len(queries)} queries via Bing MCP...")
        results = self.search_agent.run(queries)
        self._update("Search Agent", "🌐", "done", f"Retrieved {len(results)} sources")

        # Step 3: Reader Agent
        self._update("Reader Agent", "📖", "running", f"Extracting content from {len(results)} URLs...")
        chunks = self.reader_agent.run(results)
        self._update("Reader Agent", "📖", "done", f"Extracted {len(chunks)} content chunks")

        # Step 4: Synthesis Agent
        self._update("Synthesis Agent", "🧠", "running", "Synthesizing insights across all sources (GPT-4.1)...")
        summary = self.synthesis_agent.run(chunks, query)
        self._update("Synthesis Agent", "🧠", "done", "Structured summary generated")

        # Step 5: Citation Agent
        self._update("Citation Agent", "📎", "running", "Formatting APA citations for all sources...")
        citations = self.citation_agent.run(results)
        self._update("Citation Agent", "📎", "done", f"Formatted {len(citations)} citations")

        # Step 6: Critic Agent
        self._update("Critic Agent", "🔍", "running", "Validating claims & scoring confidence...")
        claims = self.critic_agent.run(summary, chunks)
        self._update("Critic Agent", "🔍", "done", f"Validated {len(claims)} claims — {sum(1 for c in claims if c.confidence=='High')} High confidence")

        elapsed = round(time.time() - start, 1)

        return ResearchReport(
            query=query,
            summary=summary,
            claims=claims,
            citations=citations,
            execution_time=elapsed,
            sources_count=len(results),
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )