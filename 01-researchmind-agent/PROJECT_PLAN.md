# 📅 ResearchMind — Project Plan
**Agents League Hackathon 2026 | June 4–14, 2026**

---

## 🎯 Project Summary

| Field | Detail |
|---|---|
| **Project Name** | ResearchMind — Multi-Agent Research Assistant |
| **Track** | 🧠 Reasoning Agents |
| **Microsoft IQ** | Foundry IQ |
| **Team Size** | 1–3 developers |
| **Deadline** | June 14, 2026 |
| **Days Remaining** | ~4 days (as of June 10, 2026) |

---

## 🗓️ Timeline & Milestones

### Day 1 — June 10, 2026 | Foundation & Setup
**Goal**: Environment ready, core agent skeleton running

| Task | Owner | Status | Est. Time |
|---|---|---|---|
| Set up Azure Foundry project & resource group | Dev Lead | 🔲 Todo | 1h |
| Configure Bing Search API + MCP connector | Dev Lead | 🔲 Todo | 30m |
| Scaffold project folder structure | Dev Lead | 🔲 Todo | 30m |
| Implement Query Agent (intent parsing + query expansion) | Dev 1 | 🔲 Todo | 2h |
| Implement Search Agent (Bing Search via MCP) | Dev 1 | 🔲 Todo | 2h |
| Set up Foundry IQ knowledge base connection | Dev 2 | 🔲 Todo | 1.5h |
| Write `.env.example` and deployment config | Dev 2 | 🔲 Todo | 30m |

**Day 1 Deliverable**: Query → Search pipeline working end-to-end

---

### Day 2 — June 11, 2026 | Core Agent Pipeline
**Goal**: Full 6-agent pipeline functional

| Task | Owner | Status | Est. Time |
|---|---|---|---|
| Implement Reader Agent (Azure Document Intelligence) | Dev 1 | 🔲 Todo | 2h |
| Implement Synthesis Agent (multi-source summarization) | Dev 1 | 🔲 Todo | 2.5h |
| Implement Citation Agent (APA/MLA/Chicago formatter) | Dev 2 | 🔲 Todo | 1.5h |
| Implement Critic Agent (hallucination detection + scoring) | Dev 2 | 🔲 Todo | 2.5h |
| Build Orchestrator Agent (coordinator/dispatcher pattern) | Dev Lead | 🔲 Todo | 2h |
| Connect all agents via Foundry Agent Service | Dev Lead | 🔲 Todo | 1.5h |
| Unit test each agent independently | All | 🔲 Todo | 1h |

**Day 2 Deliverable**: Full pipeline: Query → Search → Read → Synthesize → Cite → Critique

---

### Day 3 — June 12, 2026 | UI, Polish & Testing
**Goal**: Demo-ready product with Streamlit UI

| Task | Owner | Status | Est. Time |
|---|---|---|---|
| Build Streamlit demo UI (query input + real-time agent status) | Dev 2 | 🔲 Todo | 3h |
| Add confidence score display and citation panel | Dev 2 | 🔲 Todo | 1.5h |
| End-to-end integration testing (5+ test queries) | All | 🔲 Todo | 2h |
| Performance tuning (parallel fan-out for Search Agent) | Dev 1 | 🔲 Todo | 1.5h |
| Add Foundry observability (tracing + monitoring dashboard) | Dev Lead | 🔲 Todo | 1h |
| Error handling & graceful fallbacks | Dev 1 | 🔲 Todo | 1h |
| Write `deploy_agents.py` script | Dev Lead | 🔲 Todo | 1h |

**Day 3 Deliverable**: Polished, demo-ready app with UI

---

### Day 4 — June 13, 2026 | Demo Video & Submission Prep
**Goal**: Submission-ready package

| Task | Owner | Status | Est. Time |
|---|---|---|---|
| Record demo video (3–5 min walkthrough) | Dev Lead | 🔲 Todo | 2h |
| Finalize README.md with screenshots | Dev 2 | 🔲 Todo | 1h |
| Ensure GitHub repo is public with complete README | All | 🔲 Todo | 30m |
| Review Disclaimer — remove any confidential info | All | 🔲 Todo | 30m |
| Review Code of Conduct compliance | All | 🔲 Todo | 15m |
| Final submission via Agents League portal | Dev Lead | 🔲 Todo | 30m |
| Share on Discord for community vote | All | 🔲 Todo | 15m |

**Day 4 Deliverable**: Submitted project ✅

---

## 🏗️ Technical Milestones

```
June 10 ──────────────────────────────────────────── June 14
   │                                                      │
   ▼                                                      ▼
[Setup]──►[Query+Search]──►[Full Pipeline]──►[UI]──►[Submit]
   │            │                │            │          │
  Day 1       Day 1            Day 2        Day 3      Day 4
```

---

## ⚠️ Risk Register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Azure Foundry quota limits | Medium | High | Request quota increase early on Day 1 |
| Bing Search API rate limiting | Medium | Medium | Implement caching + retry logic |
| Critic Agent false positives | Low | Medium | Tune confidence thresholds in testing |
| Demo video too long | Low | Low | Script video in advance, keep under 5 min |
| Submission portal issues | Low | High | Submit by June 13 (1 day buffer) |

---

## 🧩 Agent Design Patterns Used

| Pattern | Agent(s) | Reference |
|---|---|---|
| **Coordinator/Dispatcher** | Orchestrator → all agents | Google Multi-Agent Patterns, 2026 |
| **Sequential Pipeline** | Query → Search → Read → Synthesize → Cite | Standard pipeline pattern |
| **Parallel Fan-out/Gather** | Search Agent (multiple URLs simultaneously) | Parallel execution pattern |
| **Generator & Critic** | Synthesis Agent + Critic Agent | Iterative refinement pattern |
| **Human-in-the-Loop** | Confidence score alerts for low-confidence claims | Safety pattern |

---

## 📦 Submission Checklist

- [ ] GitHub repository is **public**
- [ ] README.md is complete with setup instructions
- [ ] Demo video uploaded (YouTube/Vimeo link in README)
- [ ] At least one **Microsoft IQ** layer integrated (Foundry IQ ✅)
- [ ] No confidential information in repo (Disclaimer reviewed ✅)
- [ ] Code of Conduct reviewed ✅
- [ ] Submitted via Agents League portal by **June 14, 2026**
- [ ] Shared on Discord for community vote

---

## 🔗 Key Resources

| Resource | Link |
|---|---|
| Agents League Portal | https://developer.microsoft.com/en-us/reactor/series/S-1658/ |
| Microsoft Foundry Docs | https://learn.microsoft.com/en-us/azure/foundry/ |
| Foundry Agent Service | https://learn.microsoft.com/en-us/azure/foundry/agents/overview |
| Foundry IQ Docs | https://learn.microsoft.com/en-us/azure/foundry/ |
| Discord Community | https://aka.ms/agentsleague/discord |
| GitHub Starter Kits | https://github.com/microsoft/agentsleague |