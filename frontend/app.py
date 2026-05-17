import streamlit as st
import requests
import json
from datetime import datetime

API_URL = "http://localhost:8000"

# ── Page config ───────────────────────────────────────────────
st.set_page_config(
    page_title="DeepResearch Copilot",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* ── Hide default streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 2.5rem 4rem !important; max-width: 900px; }

/* ── Background ── */
.stApp {
    background: #0a0a0f;
    color: #e8e6e0;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0f0f18 !important;
    border-right: 1px solid #1e1e2e !important;
}
[data-testid="stSidebar"] * { color: #c8c6c0 !important; }

/* ── Custom header ── */
.app-header {
    margin-bottom: 2.5rem;
    padding-bottom: 1.5rem;
    border-bottom: 1px solid #1e1e2e;
}
.app-title {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #e8e6e0;
    letter-spacing: -0.03em;
    line-height: 1;
    margin-bottom: 0.3rem;
}
.app-subtitle {
    font-size: 0.85rem;
    color: #6b6b80;
    font-weight: 300;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

/* ── Step nav ── */
.step-nav {
    display: flex;
    gap: 0;
    margin-bottom: 2.5rem;
    background: #0f0f18;
    border: 1px solid #1e1e2e;
    border-radius: 10px;
    padding: 5px;
    overflow: hidden;
}
.step-pill {
    flex: 1;
    text-align: center;
    padding: 8px 4px;
    font-size: 0.72rem;
    font-weight: 500;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: #4a4a5e;
    border-radius: 7px;
    cursor: default;
    transition: all 0.2s;
}
.step-pill.active {
    background: #1a1a2e;
    color: #a78bfa;
    border: 1px solid #2e2e4e;
}
.step-pill.done {
    color: #34d399;
}
.step-pill.clickable {
    cursor: pointer;
}
.step-pill.clickable:hover {
    background: #161622;
    color: #818cf8;
}

/* ── Cards ── */
.research-card {
    background: #0f0f18;
    border: 1px solid #1e1e2e;
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
    transition: border-color 0.2s;
}
.research-card:hover { border-color: #2e2e4e; }

.card-label {
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #4a4a5e;
    margin-bottom: 0.4rem;
}
.card-title {
    font-family: 'Syne', sans-serif;
    font-size: 1rem;
    font-weight: 600;
    color: #e8e6e0;
    line-height: 1.4;
}
.card-meta {
    font-size: 0.78rem;
    color: #6b6b80;
    margin-top: 0.3rem;
}

/* ── Score badge ── */
.score-badge {
    display: inline-block;
    padding: 3px 12px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
}
.score-high { background: #064e3b; color: #34d399; border: 1px solid #065f46; }
.score-mid  { background: #451a03; color: #fb923c; border: 1px solid #7c2d12; }
.score-low  { background: #450a0a; color: #f87171; border: 1px solid #7f1d1d; }

/* ── Section title ── */
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem;
    font-weight: 700;
    color: #e8e6e0;
    margin-bottom: 0.3rem;
    letter-spacing: -0.02em;
}
.section-desc {
    font-size: 0.85rem;
    color: #6b6b80;
    margin-bottom: 1.8rem;
    font-weight: 300;
}

/* ── Streamlit widget overrides ── */
.stTextArea textarea {
    background: #0f0f18 !important;
    border: 1px solid #1e1e2e !important;
    border-radius: 10px !important;
    color: #e8e6e0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.9rem !important;
    padding: 0.9rem 1rem !important;
}
.stTextArea textarea:focus {
    border-color: #4f46e5 !important;
    box-shadow: 0 0 0 2px rgba(79,70,229,0.15) !important;
}
.stTextArea textarea::placeholder { color: #3a3a50 !important; }

.stButton > button {
    background: #1a1a2e !important;
    border: 1px solid #2e2e4e !important;
    color: #a78bfa !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    padding: 0.45rem 1.1rem !important;
    transition: all 0.2s !important;
    letter-spacing: 0.01em !important;
}
.stButton > button:hover {
    background: #23233e !important;
    border-color: #4f46e5 !important;
    color: #c4b5fd !important;
}
.stButton > button[kind="primary"] {
    background: #4f46e5 !important;
    border-color: #4f46e5 !important;
    color: #fff !important;
}
.stButton > button[kind="primary"]:hover {
    background: #4338ca !important;
}

.stSelectbox select, div[data-baseweb="select"] {
    background: #0f0f18 !important;
    border-color: #1e1e2e !important;
    color: #e8e6e0 !important;
}

/* ── Metrics ── */
[data-testid="metric-container"] {
    background: #0f0f18;
    border: 1px solid #1e1e2e;
    border-radius: 10px;
    padding: 1rem 1.2rem;
}
[data-testid="metric-container"] label {
    color: #6b6b80 !important;
    font-size: 0.72rem !important;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: #e8e6e0 !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 1.6rem !important;
    font-weight: 700 !important;
}

/* ── Expander ── */
.streamlit-expanderHeader {
    background: #0f0f18 !important;
    border: 1px solid #1e1e2e !important;
    border-radius: 8px !important;
    color: #c8c6c0 !important;
    font-size: 0.85rem !important;
}
.streamlit-expanderContent {
    background: #0a0a12 !important;
    border: 1px solid #1e1e2e !important;
    border-top: none !important;
    color: #9a9ab0 !important;
    font-size: 0.85rem !important;
}

/* ── Divider ── */
hr { border-color: #1e1e2e !important; }

/* ── Info / warning / success boxes ── */
.stAlert {
    background: #0f0f18 !important;
    border-radius: 8px !important;
    font-size: 0.83rem !important;
}

/* ── Download button ── */
.stDownloadButton > button {
    background: #064e3b !important;
    border-color: #065f46 !important;
    color: #34d399 !important;
    font-size: 0.82rem !important;
    border-radius: 8px !important;
}

/* ── Sidebar session cards ── */
.session-item {
    background: #141420;
    border: 1px solid #1e1e2e;
    border-radius: 8px;
    padding: 0.7rem 0.9rem;
    margin-bottom: 0.6rem;
}
.session-query {
    font-size: 0.78rem;
    color: #c8c6c0;
    font-weight: 400;
    margin-bottom: 0.3rem;
    line-height: 1.3;
}
.session-meta {
    font-size: 0.68rem;
    color: #4a4a5e;
}

/* ── Spinner ── */
.stSpinner > div { border-top-color: #4f46e5 !important; }

/* ── Sub-question number buttons ── */
.sq-btn-row {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    margin: 0.8rem 0 1.2rem;
}
.sq-btn {
    width: 40px; height: 40px;
    border-radius: 8px;
    background: #0f0f18;
    border: 1px solid #1e1e2e;
    color: #6b6b80;
    font-family: 'Syne', sans-serif;
    font-size: 0.9rem;
    font-weight: 700;
    cursor: pointer;
    transition: all 0.15s;
    display: flex; align-items: center; justify-content: center;
}
.sq-btn:hover  { background: #1a1a2e; border-color: #4f46e5; color: #a78bfa; }
.sq-btn.sel    { background: #1a1a2e; border-color: #4f46e5; color: #a78bfa; }

</style>
""", unsafe_allow_html=True)

# ── Session state init ─────────────────────────────────────────
for k, v in {
    "session_id": None,
    "stage": "query",        # query | plan | research | review
    "data": {},
    "num_subq": 4,           # chosen number of sub-questions
    "page": "query",         # current page user is viewing
}.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Helpers ───────────────────────────────────────────────────
def api(method, path, **kwargs):
    try:
        r = getattr(requests, method)(f"{API_URL}{path}", timeout=120, **kwargs)
        r.raise_for_status()
        return r.json(), None
    except Exception as e:
        return None, str(e)

def stage_done(s):
    order = ["query", "plan", "research", "review"]
    return order.index(s) < order.index(st.session_state.stage)

def can_visit(s):
    order = ["query", "plan", "research", "review"]
    return order.index(s) <= order.index(st.session_state.stage)

# ── App header ────────────────────────────────────────────────
st.markdown("""
<div class="app-header">
  <div class="app-title">🔬 DeepResearch Copilot</div>
  <div class="app-subtitle">Multi-agent · Human-in-the-loop · Web-sourced</div>
</div>
""", unsafe_allow_html=True)

# ── Step nav (clickable) ───────────────────────────────────────
stages_meta = [
    ("query",    "01 · Query"),
    ("plan",     "02 · Plan"),
    ("research", "03 · Research"),
    ("review",   "04 · Review"),
]

cols = st.columns(4)
for i, (s, label) in enumerate(stages_meta):
    with cols[i]:
        is_active = st.session_state.page == s
        is_done   = stage_done(s)
        can_click = can_visit(s) and not is_active

        icon = "✓ " if is_done and not is_active else ""
        if can_click:
            if st.button(f"{icon}{label}", key=f"nav_{s}", use_container_width=True):
                st.session_state.page = s
                st.rerun()
        else:
            disabled_style = "active" if is_active else ("done" if is_done else "")
            st.markdown(f"""
            <div class="step-pill {disabled_style}">{icon}{label}</div>
            """, unsafe_allow_html=True)

st.markdown("<div style='margin-bottom:1.5rem'></div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE: QUERY
# ══════════════════════════════════════════════════════════════
if st.session_state.page == "query":
    st.markdown('<div class="section-title">What do you want to research?</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Ask anything complex. The Planner agent will break it into focused sub-questions.</div>', unsafe_allow_html=True)

    query = st.text_area(
        "Research question",
        placeholder="e.g. What are the biggest risks of AI in healthcare in 2025?",
        height=110,
        label_visibility="collapsed"
    )

    # ── Sub-question count as clickable number buttons ──
    st.markdown('<div class="card-label" style="margin-top:1rem">How many sub-questions?</div>', unsafe_allow_html=True)

    btn_cols = st.columns(8)
    for i, n in enumerate([2, 3, 4, 5, 6]):
        with btn_cols[i]:
            selected = st.session_state.num_subq == n
            label = f"**{n}**" if selected else str(n)
            if st.button(label, key=f"sq_{n}", use_container_width=True):
                st.session_state.num_subq = n
                st.rerun()

    st.markdown(f'<div class="card-meta" style="margin-bottom:1.2rem">Selected: <b style="color:#a78bfa">{st.session_state.num_subq} sub-questions</b></div>', unsafe_allow_html=True)

    col1, col2 = st.columns([2, 5])
    with col1:
        if st.button("Generate Research Plan →", type="primary", disabled=not bool(query and query.strip())):
            with st.spinner("Planner agent is thinking..."):
                data, err = api("post", "/research/plan", json={
                    "query": query.strip(),
                    "max_sub_questions": st.session_state.num_subq
                })
                if err:
                    st.error(f"Error: {err}")
                else:
                    st.session_state.data = data
                    st.session_state.session_id = data["session_id"]
                    st.session_state.stage = "plan"
                    st.session_state.page  = "plan"
                    st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: PLAN
# ══════════════════════════════════════════════════════════════
elif st.session_state.page == "plan":
    data = st.session_state.data
    sub_qs = data.get("sub_questions", [])

    st.markdown('<div class="section-title">Review the Research Plan</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-desc">Query: <i>{data.get("query","")}</i></div>', unsafe_allow_html=True)

    for sq in sub_qs:
        st.markdown(f"""
        <div class="research-card">
          <div class="card-label">Sub-question {sq['id']}</div>
          <div class="card-title">{sq['question']}</div>
          <div class="card-meta">Focus · {sq.get('focus','—')}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([2, 1, 4])
    with col1:
        if st.button("✓ Approve — Start Research", type="primary"):
            with st.spinner("Researcher agent is searching the web..."):
                sid = st.session_state.session_id
                result, err = api("post", f"/research/{sid}/execute")
                if err:
                    st.error(f"Error: {err}")
                else:
                    st.session_state.data  = result
                    st.session_state.stage = "research"
                    st.session_state.page  = "research"
                    st.rerun()
    with col2:
        if st.button("← Back"):
            st.session_state.page = "query"
            st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: RESEARCH
# ══════════════════════════════════════════════════════════════
elif st.session_state.page == "research":
    data = st.session_state.data
    results = data.get("research_results", [])

    st.markdown('<div class="section-title">Research Results</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Researcher agent has gathered and synthesised answers from the web.</div>', unsafe_allow_html=True)

    for r in results:
        with st.expander(f"Q{r['sub_question_id']} · {r['question']}", expanded=False):
            st.markdown(f"<div style='color:#c8c6c0;font-size:0.88rem;line-height:1.7'>{r['answer']}</div>", unsafe_allow_html=True)
            if r.get("sources"):
                st.markdown("<div style='margin-top:0.8rem;font-size:0.72rem;color:#4a4a5e;letter-spacing:0.05em;text-transform:uppercase;margin-bottom:0.3rem'>Sources</div>", unsafe_allow_html=True)
                for src in r["sources"]:
                    st.markdown(f"<div style='font-size:0.76rem;color:#6b6b80'>→ {src}</div>", unsafe_allow_html=True)

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([2, 1, 4])
    with col1:
        if st.button("✓ Run Reviewer Agent", type="primary"):
            with st.spinner("Reviewer agent is checking quality..."):
                sid = st.session_state.session_id
                result, err = api("post", f"/research/{sid}/review")
                if err:
                    st.error(f"Error: {err}")
                else:
                    st.session_state.data  = result
                    st.session_state.stage = "review"
                    st.session_state.page  = "review"
                    st.rerun()
    with col2:
        if st.button("← Back"):
            st.session_state.page = "plan"
            st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE: REVIEW
# ══════════════════════════════════════════════════════════════
elif st.session_state.page == "review":
    data   = st.session_state.data
    review = data.get("review", {})
    score  = review.get("quality_score", 0)
    rec    = review.get("recommendation", "")

    st.markdown('<div class="section-title">Final Report</div>', unsafe_allow_html=True)

    # ── Metrics row ──
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Quality Score",    f"{score}/10")
    c2.metric("Recommendation",   rec.upper() if rec else "—")
    c3.metric("Sub-questions",    len(data.get("research_results", [])))
    c4.metric("Sources",          sum(len(r.get("sources",[])) for r in data.get("research_results",[])))

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

    # ── Reviewer feedback ──
    st.markdown('<div class="card-label">Reviewer Feedback</div>', unsafe_allow_html=True)
    col_s, col_g = st.columns(2)
    with col_s:
        st.markdown('<div class="card-meta" style="margin-bottom:0.4rem">Strengths</div>', unsafe_allow_html=True)
        for s in review.get("strengths", []):
            st.markdown(f"<div class='research-card' style='padding:0.7rem 1rem'><span style='color:#34d399;margin-right:6px'>✓</span><span style='color:#c8c6c0;font-size:0.83rem'>{s}</span></div>", unsafe_allow_html=True)
    with col_g:
        st.markdown('<div class="card-meta" style="margin-bottom:0.4rem">Gaps / improvements</div>', unsafe_allow_html=True)
        for g in review.get("gaps", []):
            st.markdown(f"<div class='research-card' style='padding:0.7rem 1rem'><span style='color:#fb923c;margin-right:6px'>⚠</span><span style='color:#c8c6c0;font-size:0.83rem'>{g}</span></div>", unsafe_allow_html=True)

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

    # ── Full answers ──
    st.markdown('<div class="card-label">Full Research Answers</div>', unsafe_allow_html=True)
    report_md = f"# Research Report\n\n**Query:** {data.get('query','')}\n\n"
    for r in data.get("research_results", []):
        with st.expander(f"Q{r['sub_question_id']} · {r['question']}", expanded=False):
            st.markdown(f"<div style='color:#c8c6c0;font-size:0.88rem;line-height:1.7'>{r['answer']}</div>", unsafe_allow_html=True)
            if r.get("sources"):
                st.markdown("<div style='margin-top:0.8rem;font-size:0.72rem;color:#4a4a5e;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:0.3rem'>Sources</div>", unsafe_allow_html=True)
                for src in r["sources"]:
                    st.markdown(f"<div style='font-size:0.76rem;color:#6b6b80'>→ {src}</div>", unsafe_allow_html=True)
        report_md += f"## Q{r['sub_question_id']}: {r['question']}\n\n{r['answer']}\n\n"
        if r.get("sources"):
            report_md += "**Sources:**\n" + "\n".join(f"- {s}" for s in r["sources"]) + "\n\n"

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([2, 2, 3])
    with col1:
        st.download_button(
            "⬇ Download Report (.md)",
            data=report_md,
            file_name=f"research_{datetime.now().strftime('%Y%m%d_%H%M')}.md",
            mime="text/markdown"
        )
    with col2:
        if st.button("➕ New Research"):
            for k in ["session_id","data"]:
                st.session_state[k] = None if k=="session_id" else {}
            st.session_state.stage = "query"
            st.session_state.page  = "query"
            st.rerun()

# ══════════════════════════════════════════════════════════════
# SIDEBAR — session history
# ══════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div style='font-family:Syne,sans-serif;font-size:1rem;font-weight:700;
         color:#e8e6e0;margin-bottom:1.2rem;padding-bottom:0.8rem;
         border-bottom:1px solid #1e1e2e'>
      Session History
    </div>
    """, unsafe_allow_html=True)

    try:
        resp = requests.get(f"{API_URL}/sessions", timeout=5)
        past = resp.json()
    except:
        past = []

    if not past:
        st.markdown("<div style='font-size:0.78rem;color:#4a4a5e'>No saved sessions yet.</div>", unsafe_allow_html=True)
    else:
        for s in past:
            if not isinstance(s, dict):   # ← add this guard
                continue
            score_val = s.get("score")
            if score_val:
                sc = int(score_val)
                cls = "score-high" if sc >= 7 else ("score-mid" if sc >= 5 else "score-low")
                score_html = f'<span class="score-badge {cls}">{sc}/10</span>'
            else:
                score_html = f'<span class="score-badge" style="background:#1a1a2e;color:#4a4a5e;border:1px solid #2e2e4e">{s["status"]}</span>'

            q = s["query"]
            short_q = q[:55] + "..." if len(q) > 55 else q

            st.markdown(f"""
            <div class="session-item">
              <div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:0.35rem'>
                <div style='font-size:0.65rem;color:#4a4a5e;font-family:monospace'>#{s['session_id']}</div>
                {score_html}
              </div>
              <div class="session-query">{short_q}</div>
            </div>
            """, unsafe_allow_html=True)

            col_l, col_d = st.columns(2)
            with col_l:
                if st.button("Load", key=f"load_{s['session_id']}"):
                    r2, err = api("get", f"/sessions/{s['session_id']}")
                    if not err:
                        st.session_state.data       = r2
                        st.session_state.session_id = s["session_id"]
                        st.session_state.stage      = s["status"]
                        st.session_state.page       = s["status"]
                        st.rerun()
            with col_d:
                if st.button("🗑", key=f"del_{s['session_id']}"):
                    api("delete", f"/sessions/{s['session_id']}")
                    st.rerun()

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    if st.button("➕ New Research", use_container_width=True):
        for k in ["session_id","data"]:
            st.session_state[k] = None if k=="session_id" else {}
        st.session_state.stage = "query"
        st.session_state.page  = "query"
        st.rerun()