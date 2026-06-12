# 🧠 Unified Reasoning Project
**Agents League Hackathon 2026 | Track: Reasoning Agents | Microsoft Foundry + Foundry IQ**

[![Track](https://img.shields.io/badge/Track-Reasoning%20Agents-purple)](https://github.com/microsoft/agentsleague)
[![Microsoft IQ](https://img.shields.io/badge/Microsoft%20IQ-Foundry%20IQ-orange)](https://learn.microsoft.com/en-us/azure/foundry/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Deadline](https://img.shields.io/badge/Deadline-June%2014%202026-red)](https://developer.microsoft.com/en-us/reactor/series/S-1658/)

---

## 🗂️ Project Overview

This repository combines two interconnected reasoning agent projects into one unified submission for the **Agents League Hackathon 2026**:

| Module | Description | Microsoft IQ |
|---|---|---|
| 🔍 **ResearchMind Agent** | 6-agent pipeline that searches, synthesizes & cites research autonomously | Foundry IQ + Foundry Agent Service |
| 🎬 **Video Diffusion Research** | Deep-dive research package on video diffusion models (2026 state of the art) | Foundry IQ (knowledge grounding) |

Both modules demonstrate **multi-step reasoning**, **grounded knowledge retrieval**, and **validated output generation** — the core pillars of the Reasoning Agents track.

---

## 📁 Repository Structure

```
unified-reasoning-project/
│
├── 📂 01-researchmind-agent/          # Multi-Agent Research Assistant
│   ├── README.md                       # Full project documentation
│   ├── ARCHITECTURE.md                 # System architecture & agent specs
│   ├── PROJECT_PLAN.md                 # 4-day build sprint plan
│   ├── VOICEOVER_SCRIPT.md             # Demo video narration script
│   ├── app.py                          # Streamlit demo UI
│   ├── agents/
│   │   └── pipeline.py                 # 6-agent orchestration pipeline
│   └── presentation/                   # 10-slide pitch deck (HTML)
│       ├── 01.html → 10.html
│
├── 📂 02-video-diffusion-research/    # Video Diffusion Deep-Dive
│   ├── MODEL_COMPARISON.md             # Detailed model comparison (11 models)
│   ├── document/
│   │   └── document.docx               # 15-page technical research document
│   ├── code/
│   │   ├── run_cogvideox.py            # CogVideoX runnable examples
│   │   └── run_wan21.py                # Wan 2.1 runnable examples
│   └── presentation/                   # 12-slide research presentation (HTML)
│       ├── 01.html → 12.html
│
├── 📂 03-pitch-deck/                  # Agents League Submission Pitch
│   └── 01.html → 10.html              # 10-slide hackathon pitch deck
│
├── 📂 04-demo-video/                  # Demo Videos
│   ├── researchmind_demo.mp4           # Original demo (23s)
│   └── researchmind_demo_captioned.mp4 # Enhanced with captions (23s)
│
└── README.md                           # This file
```

---

## 🔍 Module 1: ResearchMind — Multi-Agent Research Assistant

### What It Does
ResearchMind is a **6-agent AI pipeline** built on Microsoft Foundry that autonomously handles the entire research workflow — from query understanding to validated, cited output — in ~12 seconds.

### Agent Pipeline
```
User Query
    │
    ▼
┌─────────────────────────────────────────────┐
│         ORCHESTRATOR AGENT                  │
│    (Microsoft Foundry Agent Service)        │
└──┬──────┬──────┬──────┬──────┬─────────────┘
   │      │      │      │      │
   ▼      ▼      ▼      ▼      ▼
🕵️Query  🌐Search  📖Reader  🧠Synthesis  📎Citation  🔍Critic
Agent   Agent    Agent    Agent       Agent      Agent
```

### Key Features
- ✅ **Multi-source synthesis** — aggregates 5–10 sources per query
- ✅ **Auto citation generation** — APA, MLA, Chicago
- ✅ **Hallucination detection** — Critic Agent validates every claim
- ✅ **Parallel fan-out search** — 60–70% faster than sequential
- ✅ **Confidence scoring** — High / Medium / Low per claim
- ✅ **Foundry IQ grounding** — eliminates hallucinations

### Quick Start
```bash
cd 01-researchmind-agent
pip install streamlit requests beautifulsoup4 python-dotenv openai
python -m streamlit run app.py
```

### Microsoft IQ Integration
| Layer | Usage |
|---|---|
| **Foundry IQ** | Knowledge grounding — connects agents to verified knowledge bases |
| **Foundry Agent Service** | Orchestrates all 6 agents with state management & observability |
| **MCP (Model Context Protocol)** | Secure Bing Search + Azure Document Intelligence integration |

---

## 🎬 Module 2: Video Diffusion Research

### What It Does
A comprehensive research package on the **state of the art in video diffusion models (2026)**, demonstrating how ResearchMind's reasoning pipeline can produce publication-quality research output.

### Contents

#### 📄 15-Page Technical Document (`document/document.docx`)
- Architectural foundations (U-Net → DiT evolution)
- Flow Matching vs DDPM training objectives
- 3D attention mechanisms (Full, Factorized, VMonarch CVPR 2026)
- Model landscape: Wan 2.1, HunyuanVideo, Mochi-1, LTX-Video, CogVideoX
- Efficiency techniques: step distillation, Flash Attention, DeepCache
- Deployment guide with VRAM requirements
- Research frontiers: VideoGPA, Mesh Tokenization, MotionFlow
- 7 cited arXiv/conference sources (2026)

#### 💻 Runnable Code (`code/`)
```python
# CogVideoX — 6-second video generation
from run_cogvideox import generate_cogvideox
generate_cogvideox("A majestic eagle soaring over mountains", "eagle.mp4")

# Wan 2.1 — Consumer GPU (6GB VRAM)
from run_wan21 import generate_wan_small
generate_wan_small("Cherry blossoms falling in a Japanese garden", "garden.mp4")

# Wan 2.1 — Production quality (14B)
from run_wan21 import generate_wan_large
generate_wan_large("Cinematic city skyline at night", "city.mp4", width=1280, height=720)
```

#### 📊 Model Comparison (`MODEL_COMPARISON.md`)
Detailed comparison of 11 models including:
- Full specs table (params, resolution, duration, license, VRAM)
- Use-case decision matrix
- Architecture comparison (backbone, training objective, attention type)
- FVD benchmark scores
- Efficiency comparison

#### 🎨 12-Slide Presentation (`presentation/`)
Purple/dark theme covering:
1. Cover — Video Diffusion Models 2026
2. What is Video Diffusion?
3. Core Architecture: U-Net → DiT
4. Flow Matching vs DDPM
5. 3D Attention Mechanisms
6. The Model Landscape 2026 (bar chart)
7. Open-Weight Model Comparison
8. Efficiency Techniques
9. Hardware & Deployment Guide (VRAM chart)
10. Research Frontiers 2026
11. Applications Across Industries
12. Key Takeaways & Getting Started

---

## 🏆 Judging Criteria Alignment

| Criterion | Weight | How This Project Addresses It |
|---|---|---|
| **Accuracy & Relevance** | 20% | Foundry IQ grounding + Critic Agent validation + cited arXiv sources |
| **Reasoning & Multi-step** | 20% | 6-agent coordinator/dispatcher pipeline with explicit reasoning chains |
| **Reliability & Safety** | 20% | Hallucination detection, confidence scoring, Azure Content Safety |
| **UX & Presentation** | 15% | Streamlit real-time UI + 22 presentation slides + demo video |
| **Creativity & Originality** | 15% | Novel critic-in-the-loop citation verification + video diffusion research output |
| **Community Vote** | 10% | [Vote on Discord](https://aka.ms/agentsleague/discord) |

---

## 🚀 Getting Started

### Prerequisites
```bash
# Python 3.11+
pip install streamlit requests beautifulsoup4 python-dotenv openai httpx rich

# For video diffusion code
pip install diffusers transformers accelerate torch torchvision
pip install imageio imageio-ffmpeg sentencepiece
```

### Environment Setup
```bash
cp .env.example .env
# Add your Azure Foundry credentials:
# AZURE_FOUNDRY_PROJECT_ENDPOINT=...
# AZURE_FOUNDRY_API_KEY=...
# BING_SEARCH_API_KEY=...
```

### Run ResearchMind Demo
```bash
cd 01-researchmind-agent
python -m streamlit run app.py
# Open http://localhost:8501
```

### Run Video Diffusion Code
```bash
cd 02-video-diffusion-research/code
python run_wan21.py          # Check VRAM & see examples
python run_cogvideox.py      # CogVideoX examples
```

---

## 📺 Demo Video
Watch the full pipeline in action:
- `04-demo-video/researchmind_demo_captioned.mp4` — 23s demo with captions
- `04-demo-video/researchmind_demo.mp4` — Original demo

---

## 🔗 Key Links

| Resource | Link |
|---|---|
| Agents League Portal | https://developer.microsoft.com/en-us/reactor/series/S-1658/ |
| Microsoft Foundry Docs | https://learn.microsoft.com/en-us/azure/foundry/ |
| Foundry IQ | https://learn.microsoft.com/en-us/azure/foundry/ |
| Discord Community | https://aka.ms/agentsleague/discord |
| GitHub (Funky-Amahle) | https://github.com/Funky-Amahle/researchmind-agents-league |

---

## 📋 Submission Checklist
- [x] Repository is **public** on GitHub
- [x] README.md complete with setup instructions
- [x] Demo video included (captioned + original)
- [x] Microsoft IQ integrated (Foundry IQ ✅)
- [x] No confidential information in repo
- [x] Code of Conduct reviewed
- [ ] Submit via Agents League portal by **June 14, 2026**
- [ ] Share on Discord for community vote 🗳️

---

## 📄 License
MIT License — see LICENSE for details.

---

*Built with ❤️ for Agents League Hackathon 2026 | Microsoft Foundry + Foundry IQ*