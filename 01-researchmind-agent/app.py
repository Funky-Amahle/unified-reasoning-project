"""
ResearchMind — Streamlit Demo UI
Multi-Agent Research Assistant | Agents League Hackathon 2026
"""

import streamlit as st
import time
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from agents.pipeline import ResearchMindOrchestrator, ResearchReport

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchMind — Multi-Agent Research Assistant",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700;800&family=DM+Sans:wght@400;500;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        background-color: #0A1628;
        color: #F0F6FF;
    }

    .main { background-color: #0A1628; }
    .block-container { padding-top: 1.5rem; padding-bottom: 2rem; }

    /* Header */
    .rm-header {
        background: linear-gradient(135deg, #0F2040 0%, #0A1628 100%);
        border: 1px solid rgba(14,165,233,0.25);
        border-radius: 16px;
        padding: 2rem 2.5rem;
        margin-bottom: 1.5rem;
        position: relative;
        overflow: hidden;
    }
    .rm-header::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 3px;
        background: linear-gradient(90deg, #0EA5E9, #38BDF8, transparent);
    }
    .rm-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 2.4rem;
        font-weight: 800;
        color: #F0F6FF;
        margin: 0;
        line-height: 1.1;
    }
    .rm-title span { color: #0EA5E9; }
    .rm-subtitle {
        color: #94B8D8;
        font-size: 1rem;
        margin-top: 0.4rem;
    }
    .rm-badges {
        display: flex;
        gap: 0.6rem;
        margin-top: 1rem;
        flex-wrap: wrap;
    }
    .rm-badge {
        background: rgba(14,165,233,0.12);
        border: 1px solid rgba(14,165,233,0.3);
        border-radius: 20px;
        padding: 4px 14px;
        font-size: 0.78rem;
        font-weight: 600;
        color: #38BDF8;
        font-family: 'Space Grotesk', sans-serif;
    }

    /* Agent status cards */
    .agent-card {
        background: rgba(15,32,64,0.8);
        border: 1px solid rgba(14,165,233,0.15);
        border-radius: 10px;
        padding: 0.75rem 1rem;
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }
    .agent-card.running {
        border-color: rgba(14,165,233,0.5);
        background: rgba(14,165,233,0.08);
    }
    .agent-card.done {
        border-color: rgba(34,197,94,0.4);
        background: rgba(34,197,94,0.05);
    }

    /* Report section */
    .report-box {
        background: rgba(15,32,64,0.6);
        border: 1px solid rgba(14,165,233,0.2);
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1rem;
    }

    /* Confidence badges */
    .conf-high {
        background: rgba(34,197,94,0.15);
        border: 1px solid rgba(34,197,94,0.35);
        color: #4ade80;
        padding: 2px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
    }
    .conf-medium {
        background: rgba(234,179,8,0.15);
        border: 1px solid rgba(234,179,8,0.35);
        color: #facc15;
        padding: 2px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
    }
    .conf-low {
        background: rgba(148,184,216,0.1);
        border: 1px solid rgba(148,184,216,0.25);
        color: #94B8D8;
        padding: 2px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
    }

    /* Metric cards */
    .metric-row {
        display: flex;
        gap: 1rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background: rgba(14,165,233,0.08);
        border: 1px solid rgba(14,165,233,0.2);
        border-radius: 10px;
        padding: 0.75rem 1.25rem;
        text-align: center;
        flex: 1;
    }
    .metric-value {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.8rem;
        font-weight: 700;
        color: #0EA5E9;
    }
    .metric-label {
        font-size: 0.75rem;
        color: #94B8D8;
        margin-top: 2px;
    }

    /* Sidebar */
    .css-1d391kg { background-color: #0F2040; }
    section[data-testid="stSidebar"] {
        background-color: #0F2040;
        border-right: 1px solid rgba(14,165,233,0.15);
    }

    /* Input */
    .stTextInput > div > div > input {
        background-color: #0F2040 !important;
        border: 1px solid rgba(14,165,233,0.3) !important;
        color: #F0F6FF !important;
        border-radius: 8px !important;
        font-family: 'DM Sans', sans-serif !important;
    }
    .stTextArea > div > div > textarea {
        background-color: #0F2040 !important;
        border: 1px solid rgba(14,165,233,0.3) !important;
        color: #F0F6FF !important;
        border-radius: 8px !important;
    }

    /* Button */
    .stButton > button {
        background: linear-gradient(135deg, #0EA5E9, #1E6FBF) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        padding: 0.6rem 2rem !important;
        width: 100% !important;
        box-shadow: 0 4px 20px rgba(14,165,233,0.3) !important;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #38BDF8, #0EA5E9) !important;
        box-shadow: 0 6px 24px rgba(14,165,233,0.45) !important;
    }

    /* Divider */
    hr { border-color: rgba(14,165,233,0.15) !important; }

    /* Hide streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0;'>
        <div style='font-family: Space Grotesk; font-size:1.4rem; font-weight:800; color:#F0F6FF;'>
            🔍 Research<span style='color:#0EA5E9;'>Mind</span>
        </div>
        <div style='color:#94B8D8; font-size:0.8rem; margin-top:4px;'>Multi-Agent Research Assistant</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### ⚙️ Settings")

    citation_format = st.selectbox(
        "Citation Format",
        ["APA", "MLA", "Chicago"],
        index=0
    )

    max_sources = st.slider("Max Sources", 4, 10, 8)

    confidence_threshold = st.select_slider(
        "Min Confidence",
        options=["Low", "Medium", "High"],
        value="Medium"
    )

    st.markdown("---")
    st.markdown("### 🤖 Agent Pipeline")

    agents = [
        ("🕵️", "Query Agent", "Intent & expansion"),
        ("🌐", "Search Agent", "Parallel retrieval"),
        ("📖", "Reader Agent", "Content extraction"),
        ("🧠", "Synthesis Agent", "Summarization"),
        ("📎", "Citation Agent", "Reference formatting"),
        ("🔍", "Critic Agent", "Validation & scoring"),
    ]

    for icon, name, role in agents:
        st.markdown(f"""
        <div style='display:flex; align-items:center; gap:8px; padding:6px 0; border-bottom:1px solid rgba(14,165,233,0.08);'>
            <span style='font-size:1.1rem;'>{icon}</span>
            <div>
                <div style='font-family:Space Grotesk; font-size:0.82rem; font-weight:600; color:#F0F6FF;'>{name}</div>
                <div style='font-size:0.7rem; color:#94B8D8;'>{role}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.72rem; color:#94B8D8; text-align:center;'>
        Built with <span style='color:#0EA5E9; font-weight:600;'>Microsoft Foundry</span><br>
        + <span style='color:#38BDF8;'>Foundry IQ</span><br><br>
        🏆 Agents League Hackathon 2026<br>
        Track: Reasoning Agents
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# MAIN HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div class="rm-header">
    <h1 class="rm-title">Research<span>Mind</span></h1>
    <div class="rm-subtitle">Autonomous Multi-Agent Research Assistant — Search · Synthesize · Cite · Validate</div>
    <div class="rm-badges">
        <span class="rm-badge">🧠 Reasoning Agents</span>
        <span class="rm-badge">⚡ Microsoft Foundry</span>
        <span class="rm-badge">🔒 Foundry IQ</span>
        <span class="rm-badge">🏆 Agents League 2026</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SAMPLE QUERIES
# ─────────────────────────────────────────────
st.markdown("#### 💡 Try a Sample Query")
sample_queries = [
    "What are the latest AI agent frameworks in 2026?",
    "How does Microsoft Foundry compare to LangGraph for enterprise agents?",
    "What are the best practices for multi-agent system design?",
    "How is Foundry IQ used for knowledge grounding in AI agents?",
]

cols = st.columns(2)
selected_sample = None
for i, q in enumerate(sample_queries):
    with cols[i % 2]:
        if st.button(f"📌 {q[:55]}...", key=f"sample_{i}"):
            selected_sample = q

st.markdown("---")

# ─────────────────────────────────────────────
# QUERY INPUT
# ─────────────────────────────────────────────
if selected_sample:
    default_query = selected_sample
else:
    default_query = st.session_state.get("last_query", "")

query = st.text_input(
    "🔍 Enter your research query",
    value=default_query,
    placeholder="e.g. What are the latest AI agent frameworks in 2026?",
    key="query_input"
)

run_btn = st.button("🚀 Run ResearchMind Pipeline", key="run_btn")

# ─────────────────────────────────────────────
# PIPELINE EXECUTION
# ─────────────────────────────────────────────
if run_btn and query.strip():
    st.session_state["last_query"] = query

    st.markdown("---")
    st.markdown("### ⚡ Pipeline Execution")

    # Agent status placeholders
    agent_placeholders = {}
    agent_names = ["Query Agent", "Search Agent", "Reader Agent", "Synthesis Agent", "Citation Agent", "Critic Agent"]
    agent_icons = {"Query Agent": "🕵️", "Search Agent": "🌐", "Reader Agent": "📖",
                   "Synthesis Agent": "🧠", "Citation Agent": "📎", "Critic Agent": "🔍"}

    col_left, col_right = st.columns([1, 1])

    with col_left:
        st.markdown("**Agent Status**")
        for name in agent_names:
            agent_placeholders[name] = st.empty()
            agent_placeholders[name].markdown(f"""
            <div class="agent-card">
                <span style='font-size:1.2rem;'>{agent_icons[name]}</span>
                <div>
                    <div style='font-family:Space Grotesk; font-weight:600; font-size:0.88rem;'>{name}</div>
                    <div style='color:#94B8D8; font-size:0.75rem;'>⏳ Waiting...</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with col_right:
        progress_placeholder = st.empty()
        progress_placeholder.markdown("""
        <div style='background:rgba(15,32,64,0.6); border:1px solid rgba(14,165,233,0.2); border-radius:12px; padding:1.5rem; text-align:center;'>
            <div style='font-size:2rem; margin-bottom:0.5rem;'>⏳</div>
            <div style='font-family:Space Grotesk; font-weight:700; color:#F0F6FF;'>Pipeline Starting...</div>
            <div style='color:#94B8D8; font-size:0.85rem; margin-top:0.3rem;'>Initializing agents</div>
        </div>
        """, unsafe_allow_html=True)

    # Progress bar
    progress_bar = st.progress(0)
    status_text = st.empty()

    completed_agents = []

    def agent_callback(agent_name, icon, status, detail):
        if status == "running":
            agent_placeholders[agent_name].markdown(f"""
            <div class="agent-card running">
                <span style='font-size:1.2rem;'>{icon}</span>
                <div style='flex:1;'>
                    <div style='font-family:Space Grotesk; font-weight:600; font-size:0.88rem; color:#0EA5E9;'>{agent_name} <span style='color:#38BDF8; font-size:0.7rem;'>● RUNNING</span></div>
                    <div style='color:#94B8D8; font-size:0.75rem;'>{detail}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            progress_placeholder.markdown(f"""
            <div style='background:rgba(14,165,233,0.08); border:1px solid rgba(14,165,233,0.3); border-radius:12px; padding:1.5rem; text-align:center;'>
                <div style='font-size:2rem; margin-bottom:0.5rem;'>{icon}</div>
                <div style='font-family:Space Grotesk; font-weight:700; color:#0EA5E9;'>{agent_name}</div>
                <div style='color:#94B8D8; font-size:0.85rem; margin-top:0.3rem;'>{detail}</div>
            </div>
            """, unsafe_allow_html=True)

        elif status == "done":
            completed_agents.append(agent_name)
            progress = len(completed_agents) / 6
            progress_bar.progress(progress)
            status_text.markdown(f"<span style='color:#4ade80; font-size:0.85rem;'>✅ {agent_name} complete</span>", unsafe_allow_html=True)

            agent_placeholders[agent_name].markdown(f"""
            <div class="agent-card done">
                <span style='font-size:1.2rem;'>{icon}</span>
                <div style='flex:1;'>
                    <div style='font-family:Space Grotesk; font-weight:600; font-size:0.88rem; color:#4ade80;'>{agent_name} <span style='font-size:0.7rem;'>✅ DONE</span></div>
                    <div style='color:#94B8D8; font-size:0.75rem;'>{detail}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Run pipeline
    orchestrator = ResearchMindOrchestrator(callback=agent_callback)
    report = orchestrator.research(query)

    progress_bar.progress(1.0)
    status_text.markdown("<span style='color:#4ade80; font-size:0.9rem; font-weight:600;'>✅ Pipeline Complete!</span>", unsafe_allow_html=True)

    progress_placeholder.markdown(f"""
    <div style='background:rgba(34,197,94,0.08); border:1px solid rgba(34,197,94,0.3); border-radius:12px; padding:1.5rem; text-align:center;'>
        <div style='font-size:2rem; margin-bottom:0.5rem;'>✅</div>
        <div style='font-family:Space Grotesk; font-weight:700; color:#4ade80;'>Report Ready!</div>
        <div style='color:#94B8D8; font-size:0.85rem; margin-top:0.3rem;'>Completed in {report.execution_time}s</div>
    </div>
    """, unsafe_allow_html=True)

    # ─────────────────────────────────────────────
    # RESULTS
    # ─────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### 📄 Research Report")

    # Metrics row
    high_count = sum(1 for c in report.claims if c.confidence == "High")
    med_count = sum(1 for c in report.claims if c.confidence == "Medium")
    low_count = sum(1 for c in report.claims if c.confidence == "Low")

    m1, m2, m3, m4, m5 = st.columns(5)
    with m1:
        st.metric("⏱️ Time", f"{report.execution_time}s")
    with m2:
        st.metric("📚 Sources", report.sources_count)
    with m3:
        st.metric("🟢 High Conf.", high_count)
    with m4:
        st.metric("🟡 Medium", med_count)
    with m5:
        st.metric("📎 Citations", len(report.citations))

    st.markdown("---")

    # Tabs for report sections
    tab1, tab2, tab3 = st.tabs(["📝 Summary", "🔍 Validated Claims", "📎 Citations"])

    with tab1:
        st.markdown(f"""
        <div style='background:rgba(15,32,64,0.6); border:1px solid rgba(14,165,233,0.2); border-radius:12px; padding:1.5rem;'>
            <div style='font-family:Space Grotesk; font-size:0.78rem; color:#0EA5E9; text-transform:uppercase; letter-spacing:0.1em; margin-bottom:0.75rem;'>
                Query: {report.query}
            </div>
        """, unsafe_allow_html=True)
        st.markdown(report.summary)
        st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        st.markdown("**Claims validated by Critic Agent:**")
        for claim in report.claims:
            conf_class = f"conf-{claim.confidence.lower()}"
            st.markdown(f"""
            <div style='background:rgba(15,32,64,0.5); border:1px solid rgba(14,165,233,0.12); border-radius:8px; padding:0.75rem 1rem; margin-bottom:0.5rem; display:flex; align-items:flex-start; gap:0.75rem;'>
                <span class="{conf_class}">{claim.confidence}</span>
                <span style='color:#F0F6FF; font-size:0.9rem; line-height:1.5;'>{claim.text}</span>
            </div>
            """, unsafe_allow_html=True)

    with tab3:
        st.markdown("**Auto-generated APA References:**")
        for cit in report.citations:
            st.markdown(f"""
            <div style='background:rgba(15,32,64,0.5); border-left:3px solid #0EA5E9; padding:0.75rem 1rem; margin-bottom:0.6rem; border-radius:0 8px 8px 0;'>
                <div style='font-family:Space Grotesk; font-weight:600; color:#38BDF8; font-size:0.82rem; margin-bottom:3px;'>[{cit.index}] {cit.source}</div>
                <div style='color:#94B8D8; font-size:0.82rem; font-style:italic;'>{cit.apa}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(f"""
    <div style='text-align:center; color:#94B8D8; font-size:0.78rem;'>
        ResearchMind · Agents League Hackathon 2026 · Powered by Microsoft Foundry + Foundry IQ · {report.timestamp}
    </div>
    """, unsafe_allow_html=True)

elif run_btn and not query.strip():
    st.warning("⚠️ Please enter a research query first.")

else:
    # Welcome state
    st.markdown("""
    <div style='background:rgba(15,32,64,0.4); border:1px solid rgba(14,165,233,0.15); border-radius:12px; padding:2rem; text-align:center; margin-top:1rem;'>
        <div style='font-size:3rem; margin-bottom:1rem;'>🔍</div>
        <div style='font-family:Space Grotesk; font-size:1.3rem; font-weight:700; color:#F0F6FF; margin-bottom:0.5rem;'>Ready to Research</div>
        <div style='color:#94B8D8; font-size:0.9rem; max-width:500px; margin:0 auto; line-height:1.6;'>
            Enter a research query above or click a sample query to watch the 6-agent pipeline in action.
            ResearchMind will search, synthesize, cite, and validate your research automatically.
        </div>
        <div style='margin-top:1.5rem; display:flex; justify-content:center; gap:1rem; flex-wrap:wrap;'>
            <span style='background:rgba(14,165,233,0.1); border:1px solid rgba(14,165,233,0.25); border-radius:20px; padding:4px 14px; font-size:0.78rem; color:#38BDF8;'>6 Specialized Agents</span>
            <span style='background:rgba(14,165,233,0.1); border:1px solid rgba(14,165,233,0.25); border-radius:20px; padding:4px 14px; font-size:0.78rem; color:#38BDF8;'>Foundry IQ Grounding</span>
            <span style='background:rgba(14,165,233,0.1); border:1px solid rgba(14,165,233,0.25); border-radius:20px; padding:4px 14px; font-size:0.78rem; color:#38BDF8;'>Auto Citations</span>
            <span style='background:rgba(14,165,233,0.1); border:1px solid rgba(14,165,233,0.25); border-radius:20px; padding:4px 14px; font-size:0.78rem; color:#38BDF8;'>Hallucination Detection</span>
        </div>
    </div>
    """, unsafe_allow_html=True)