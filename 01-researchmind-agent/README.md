# 🔍 ResearchMind — Multi-Agent Research Assistant

> **Agents League Hackathon 2026 | Track: 🧠 Reasoning Agents**
> Built with Microsoft Foundry + Foundry IQ

[![Agents League](https://img.shields.io/badge/Agents%20League-2026-blue)](https://developer.microsoft.com/en-us/reactor/series/S-1658/)
[![Track](https://img.shields.io/badge/Track-Reasoning%20Agents-purple)](https://github.com/microsoft/agentsleague)
[![Microsoft IQ](https://img.shields.io/badge/Microsoft%20IQ-Foundry%20IQ-orange)](https://learn.microsoft.com/en-us/azure/foundry/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 📌 Project Overview

**ResearchMind** is a multi-agent AI system that autonomously **searches**, **summarizes**, and **cites** information from the web — delivering structured, reliable research reports in seconds.

Instead of a single monolithic AI, ResearchMind uses a **pipeline of specialized agents**, each with a distinct role:

| Agent | Role |
|---|---|
| 🕵️ **Query Agent** | Understands user intent and generates optimized search queries |
| 🌐 **Search Agent** | Retrieves relevant web content using Bing Search via Foundry tools |
| 📖 **Reader Agent** | Extracts and cleans key information from raw web pages |
| 🧠 **Synthesis Agent** | Summarizes findings into coherent, structured insights |
| 📎 **Citation Agent** | Formats and validates source references (APA/MLA/Chicago) |
| 🔍 **Critic Agent** | Reviews output for accuracy, completeness, and hallucination risks |

---

## 🎯 Problem Statement

Researchers, students, and professionals spend **hours** manually searching, reading, and synthesizing information from multiple sources. Existing AI tools either:
- Hallucinate facts without citations
- Return shallow summaries without depth
- Cannot reason across multiple sources simultaneously

**ResearchMind solves this** by combining multi-step reasoning with grounded, cited outputs — powered by Microsoft Foundry's agent orchestration and Foundry IQ's knowledge layer.

---

## 🏗️ Architecture

```
User Query
    │
    ▼
┌─────────────────────────────────────────────────────┐
│              ORCHESTRATOR AGENT                      │
│         (Microsoft Foundry Agent Service)            │
└──────┬──────────────────────────────────────────────┘
       │
       ├──► 🕵️ Query Agent      → Reformulates & expands query
       │
       ├──► 🌐 Search Agent     → Bing Search API (parallel calls)
       │         │
       │         ▼
       ├──► 📖 Reader Agent     → Extracts content from URLs
       │         │
       │         ▼
       ├──► 🧠 Synthesis Agent  → Summarizes across sources
       │         │
       │         ▼
       ├──► 📎 Citation Agent   → Formats references
       │         │
       │         ▼
       └──► 🔍 Critic Agent     → Validates & scores output
                 │
                 ▼
         📄 Final Research Report
```

### Microsoft IQ Integration
- **Foundry IQ**: Powers the knowledge grounding layer — connects agents to verified knowledge bases and ensures factual accuracy
- **Foundry Agent Service**: Hosts and orchestrates all agents with built-in state management, memory, and observability
- **Model Context Protocol (MCP)**: Enables secure tool integration (Bing Search, document readers)

---

## 🚀 Features

- ✅ **Multi-source synthesis** — aggregates 5-10 sources per query
- ✅ **Automatic citation generation** — APA, MLA, or Chicago format
- ✅ **Hallucination detection** — Critic agent flags unverified claims
- ✅ **Parallel search execution** — fan-out/gather pattern for speed
- ✅ **Structured output** — Markdown reports with sections, bullets, and references
- ✅ **Confidence scoring** — each claim rated High / Medium / Low confidence
- ✅ **Foundry IQ grounding** — knowledge base integration for domain-specific queries

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Agent Orchestration | Microsoft Foundry Agent Service |
| Intelligence Layer | Foundry IQ |
| Language Model | GPT-4.1 via Azure AI Foundry |
| Search Tool | Bing Search API (via MCP) |
| Web Reader | Azure Document Intelligence |
| SDK | Azure AI Foundry Python SDK |
| Frontend | Streamlit (demo UI) |
| Language | Python 3.11+ |

---

## 📋 Prerequisites

- Azure subscription with Microsoft Foundry access
- Python 3.11+
- Azure CLI installed
- Bing Search API key

---

## ⚡ Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/researchmind-agents-league
cd researchmind-agents-league
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment variables
```bash
cp .env.example .env
# Edit .env with your Azure credentials
```

```env
AZURE_FOUNDRY_PROJECT_ENDPOINT=https://your-project.api.azureml.ms
AZURE_FOUNDRY_API_KEY=your_api_key
BING_SEARCH_API_KEY=your_bing_key
AZURE_SUBSCRIPTION_ID=your_subscription_id
```

### 4. Deploy agents to Foundry
```bash
python scripts/deploy_agents.py
```

### 5. Run the demo
```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
researchmind-agents-league/
├── agents/
│   ├── orchestrator.py       # Main orchestrator agent
│   ├── query_agent.py        # Query reformulation agent
│   ├── search_agent.py       # Web search agent
│   ├── reader_agent.py       # Content extraction agent
│   ├── synthesis_agent.py    # Summarization agent
│   ├── citation_agent.py     # Citation formatting agent
│   └── critic_agent.py       # Output validation agent
├── tools/
│   ├── bing_search.py        # Bing Search MCP tool
│   ├── doc_reader.py         # Azure Document Intelligence tool
│   └── foundry_iq.py         # Foundry IQ knowledge connector
├── config/
│   ├── agent_config.yaml     # Agent definitions and prompts
│   └── foundry_config.yaml   # Foundry deployment settings
├── scripts/
│   ├── deploy_agents.py      # Deployment script
│   └── test_pipeline.py      # End-to-end test runner
├── app.py                    # Streamlit demo UI
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🧪 Example Usage

```python
from agents.orchestrator import ResearchMindOrchestrator

orchestrator = ResearchMindOrchestrator()

result = orchestrator.research(
    query="What are the latest breakthroughs in quantum computing in 2026?",
    citation_format="APA",
    max_sources=8,
    confidence_threshold=0.7
)

print(result.summary)
print(result.citations)
print(result.confidence_scores)
```

**Sample Output:**
```
## Research Report: Quantum Computing Breakthroughs 2026

### Key Findings
- Microsoft announced topological qubit milestone achieving 99.9% fidelity (High confidence)
- Google's Willow chip demonstrated 10^25x speedup on benchmark tasks (High confidence)
- IBM roadmap targets 100,000 qubit systems by 2028 (Medium confidence)

### Sources
[1] Nature, "Topological Qubits Achieve Error Correction Milestone", March 2026
[2] Google AI Blog, "Willow Quantum Processor Results", January 2026
...
```

---

## 🎬 Demo Video

📺 [Watch the Demo](https://youtu.be/YOUR_DEMO_LINK)

The demo showcases:
1. User submits a research query
2. Orchestrator dispatches specialized agents
3. Parallel search and reading in real-time
4. Synthesis and citation generation
5. Critic agent validation and confidence scoring

---

## 📊 Judging Criteria Alignment

| Criterion | How ResearchMind Addresses It |
|---|---|
| **Accuracy & Relevance (20%)** | Foundry IQ grounding + Critic agent validation |
| **Reasoning & Multi-step (20%)** | 6-agent pipeline with coordinator/dispatcher pattern |
| **Reliability & Safety (20%)** | Hallucination detection, confidence scoring, content safety |
| **UX & Presentation (15%)** | Clean Streamlit UI with real-time agent status |
| **Creativity & Originality (15%)** | Novel critic-in-the-loop citation verification |
| **Community Vote (10%)** | [Vote on Discord](https://aka.ms/agentsleague/discord) |

---

## 🤝 Contributing

This project was built for the **Agents League Hackathon 2026**. Contributions, feedback, and forks are welcome!

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- [Microsoft Foundry Team](https://ai.azure.com/) for the agent platform
- [Agents League](https://developer.microsoft.com/en-us/reactor/series/S-1658/) for the challenge
- [Microsoft Reactor](https://developer.microsoft.com/en-us/reactor/) for live battle inspiration