import html
import streamlit as st

from src.utils import paper_url

def inject_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
        :root{--ink:#172033;--muted:#667085;--line:#e5e7eb;--soft:#f7f8fb;--accent:#5b5bd6;--accent2:#7c3aed}
        .stApp{background:linear-gradient(180deg,#f8f9fc 0,#fff 45%);color:var(--ink)}
        h1,h2,h3{font-family:'Space Grotesk',sans-serif!important;color:var(--ink)}
        p,div,label,button{font-family:'DM Sans',sans-serif}
        [data-testid="stSidebar"]{background:#fafbfe;border-right:1px solid var(--line)}
        .hero{padding:3.5rem 0 1.8rem;max-width:850px}
        .eyebrow{font:700 .72rem 'DM Sans';letter-spacing:.14em;color:var(--accent);text-transform:uppercase}
        .hero h1{font-size:clamp(2.8rem,7vw,5.2rem);line-height:.98;margin:.4rem 0 1rem}
        .hero p{font-size:1.08rem;line-height:1.7;color:var(--muted);max-width:720px}
        .result-head{margin:2.4rem 0 1rem}
        .result-head h2{margin:.2rem 0}
        .result-head p{color:var(--muted)}
        .paper{border:1px solid var(--line);border-radius:18px;padding:1.2rem 1.25rem;margin:.8rem 0;background:white;box-shadow:0 8px 25px rgba(16,24,40,.045)}
        .paper-top{display:flex;justify-content:space-between;gap:1rem}
        .rank{color:var(--accent);font-weight:700}
        .score{background:#ecfdf3;color:#166534;padding:.3rem .6rem;border-radius:999px;font-weight:700;font-size:.78rem}
        .paper h3{font-size:1.25rem;margin:.55rem 0 .25rem}
        .meta{color:var(--muted);font-size:.88rem}
        .topic{display:inline-block;background:#f2f4f7;color:#475467;padding:.25rem .55rem;border-radius:999px;margin:.6rem .35rem 0 0;font-size:.76rem}
        .why{background:#f8f9ff;border-left:3px solid #a5b4fc;padding:.7rem .8rem;margin:.8rem 0;color:#475467;font-size:.9rem}
        .abstract{color:#667085;line-height:1.65;font-size:.92rem}
        .empty{text-align:center;border:1px dashed #d0d5dd;border-radius:20px;padding:4rem 1rem;margin-top:1.5rem;background:#fcfcfd}
        .empty-icon{font-size:2rem;color:var(--accent)}
        .empty h3{margin:.5rem 0}
        .empty p{color:var(--muted)}
        .chips span{display:inline-block;background:#f2f4f7;border-radius:999px;padding:.35rem .7rem;margin:.25rem;font-size:.78rem;color:#475467}
        .stButton button,.stLinkButton a{border-radius:10px!important}
        </style>
        """,
        unsafe_allow_html=True,
    )

def render_sidebar(paper_count: int) -> dict:
    with st.sidebar:
        st.markdown("## 🔎 ResearchLens")
        st.caption("Fast research discovery")
        st.divider()
        top_k = st.slider("Results", 3, 20, 8)
        min_score = st.slider("Minimum similarity", 0.0, 0.6, 0.05, 0.05)
        recent = st.toggle("Prefer newer papers", value=False)
        st.divider()
        st.caption(f"Corpus: {paper_count:,} papers")
        st.caption("Fast mode uses a cached TF-IDF index, so normal searches are designed to return in seconds.")
    return {"top_k": top_k, "min_score": min_score, "recent": recent}

def render_paper_card(item: dict, rank: int):
    paper = item["paper"]
    title = html.escape(paper.get("title", "Untitled"))
    authors = html.escape(item.get("authors") or "Authors unavailable")
    abstract = html.escape(paper.get("abstract", ""))
    preview = abstract[:420] + ("…" if len(abstract) > 420 else "")
    year = html.escape(str(paper.get("year", "")))
    venue = html.escape(str(paper.get("venue", "")))
    score = max(0, min(1, item["score"]))
    topics = item.get("topics") or ["semantic match"]
    st.markdown(
        f"""
        <article class="paper">
          <div class="paper-top"><span class="rank">#{rank}</span><span class="score">{score:.0%} match</span></div>
          <h3>{title}</h3>
          <div class="meta">{authors} · {year} · {venue}</div>
          <div>{''.join(f'<span class="topic">{html.escape(t)}</span>' for t in topics)}</div>
          <div class="why"><strong>Why this result</strong><br>{html.escape(item["why"])}</div>
          <div class="abstract">{preview}</div>
        </article>
        """,
        unsafe_allow_html=True,
    )
    url = paper_url(paper)
    if url:
        st.link_button("Read paper ↗", url, use_container_width=False)
