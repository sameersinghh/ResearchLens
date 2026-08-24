from __future__ import annotations

import numpy as np
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize

from .utils import authors_text, paper_text, tokenize

@st.cache_resource(show_spinner=False)
def _build_index(texts: tuple[str, ...]):
    vectorizer = TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2),
        min_df=1,
        max_df=0.98,
        sublinear_tf=True,
        max_features=120_000,
        token_pattern=r"(?u)\b[A-Za-z][A-Za-z0-9-]{2,}\b",
    )
    matrix = vectorizer.fit_transform(texts)
    return vectorizer, normalize(matrix)

def _year(paper: dict) -> int:
    try:
        return int(str(paper.get("year", "")).strip())
    except (TypeError, ValueError):
        return 0

def _topics(query: str, paper: dict, limit: int = 4) -> list[str]:
    q = set(tokenize(query))
    overlap = {}
    for token in tokenize(paper_text(paper)):
        if token in q:
            overlap[token] = overlap.get(token, 0) + 1
    return sorted(overlap, key=overlap.get, reverse=True)[:limit]

def _why(topics: list[str]) -> str:
    if not topics:
        return "The paper has strong overall text similarity to your research description."
    joined = ", ".join(topics[:3])
    return f"Strongest vocabulary overlap appears around {joined}."

@st.cache_data(show_spinner=False)
def _rank(query: str, texts: tuple[str, ...], years: tuple[int, ...], top_k: int, min_score: float, prioritize_recent: bool):
    vectorizer, matrix = _build_index(texts)
    q = vectorizer.transform([query])
    scores = (matrix @ normalize(q).T).toarray().ravel()
    candidates = []
    for i, score in enumerate(scores):
        adjusted = float(score)
        if prioritize_recent and years[i]:
            adjusted += min(0.08, max(0, years[i] - 2016) * 0.004)
        if adjusted >= min_score:
            candidates.append((adjusted, float(score), i))
    candidates.sort(reverse=True)
    return candidates[:top_k]

def recommend(query: str, papers: list[dict], *, top_k: int = 8, min_score: float = 0.05, prioritize_recent: bool = False):
    texts = tuple(paper_text(p) for p in papers)
    years = tuple(_year(p) for p in papers)
    ranked = _rank(query, texts, years, top_k, min_score, prioritize_recent)
    results = []
    for rank_score, raw_score, idx in ranked:
        paper = papers[idx]
        topics = _topics(query, paper)
        results.append({
            "paper": paper,
            "score": raw_score,
            "rank_score": rank_score,
            "topics": topics,
            "why": _why(topics),
            "authors": authors_text(paper),
        })
    return results
