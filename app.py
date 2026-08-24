import streamlit as st

from components.ui import inject_css, render_paper_card, render_sidebar
from src.data import load_papers
from src.recommender import recommend
from src.utils import build_query, validate_query

st.set_page_config(
    page_title="ResearchLens",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_css()

if "results" not in st.session_state:
    st.session_state.results = []
if "saved" not in st.session_state:
    st.session_state.saved = {}
if "last_query" not in st.session_state:
    st.session_state.last_query = ""
if "mode" not in st.session_state:
    st.session_state.mode = "Fast"

papers = load_papers()
settings = render_sidebar(len(papers))

st.markdown(
    """
    <div class="hero">
      <div class="eyebrow">RESEARCH DISCOVERY</div>
      <h1>Find the papers<br>that matter.</h1>
      <p>Describe your research, paste a paper, or enter a title. ResearchLens ranks the most relevant papers without making you wait.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

mode = st.segmented_control(
    "Input",
    ["Research idea", "Paper title", "Title + abstract"],
    default="Research idea",
    label_visibility="collapsed",
)

query = ""
title = ""
abstract = ""

if mode == "Research idea":
    query = st.text_area(
        "Research idea",
        height=150,
        placeholder="Example: Efficient transformer architectures for long-context language understanding...",
        label_visibility="collapsed",
    )
elif mode == "Paper title":
    title = st.text_input(
        "Paper title",
        placeholder="Example: Attention Is All You Need",
        label_visibility="collapsed",
    )
    query = build_query(mode, title, "")
else:
    c1, c2 = st.columns([1, 1])
    with c1:
        title = st.text_input("Paper title", placeholder="Paper title")
    with c2:
        abstract = st.text_area("Abstract", height=120, placeholder="Paste the abstract...")
    query = build_query(mode, title, abstract)

b1, b2, b3 = st.columns([1.4, 1, 1])
with b1:
    find = st.button("🔎 Find related papers", type="primary", use_container_width=True)
with b2:
    if st.button("Clear", use_container_width=True):
        st.session_state.results = []
        st.session_state.last_query = ""
        st.rerun()
with b3:
    st.caption(f"{len(papers):,} papers in corpus")

if find:
    ok, message = validate_query(query)
    if not ok:
        st.warning(message)
    else:
        with st.spinner("Finding the closest research..."):
            results = recommend(
                query,
                papers,
                top_k=settings["top_k"],
                min_score=settings["min_score"],
                prioritize_recent=settings["recent"],
            )
        st.session_state.results = results
        st.session_state.last_query = query

results = st.session_state.results

if results:
    st.markdown(
        f'<div class="result-head"><div><div class="eyebrow">RESULTS</div><h2>Related research</h2><p>{len(results)} ranked matches for your query.</p></div></div>',
        unsafe_allow_html=True,
    )
    for rank, item in enumerate(results, 1):
        render_paper_card(item, rank)
else:
    st.markdown(
        """
        <div class="empty">
          <div class="empty-icon">✦</div>
          <h3>Your research workspace is ready.</h3>
          <p>Start with a research problem, a paper title, or a title + abstract.</p>
          <div class="chips">
            <span>NLP</span><span>Machine Learning</span><span>Computer Vision</span><span>Transformers</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

if st.session_state.saved:
    with st.expander(f"Saved papers · {len(st.session_state.saved)}"):
        for paper in st.session_state.saved.values():
            st.markdown(f"**{paper['title']}**")
            if paper.get("url"):
                st.link_button("Open paper ↗", paper["url"])
