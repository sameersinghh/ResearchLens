import json

import requests
import streamlit as st

from .config import DATASET_URL, PAPERS_PATH
from .utils import clean_text

def _normalise(paper: dict, index: int) -> dict:
    return {
        "_id": str(paper.get("id") or paper.get("paper_id") or index),
        "title": clean_text(paper.get("title")) or f"Untitled paper {index + 1}",
        "abstract": clean_text(paper.get("abstract")),
        "authors": paper.get("authors", paper.get("author", [])),
        "year": str(paper.get("year", "")),
        "venue": clean_text(paper.get("venue", "EMNLP")),
        "url": clean_text(paper.get("url") or paper.get("acl_url") or paper.get("link")),
    }

def _download() -> list[dict]:
    response = requests.get(DATASET_URL, timeout=20)
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, list):
        raise ValueError("Unexpected research-paper dataset format.")
    PAPERS_PATH.parent.mkdir(parents=True, exist_ok=True)
    PAPERS_PATH.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    return payload

@st.cache_data(show_spinner=False)
def load_papers() -> list[dict]:
    try:
        if PAPERS_PATH.exists():
            raw = json.loads(PAPERS_PATH.read_text(encoding="utf-8"))
        else:
            raw = _download()
    except Exception:
        if not PAPERS_PATH.exists():
            raise
        raw = json.loads(PAPERS_PATH.read_text(encoding="utf-8"))
    return [_normalise(p, i) for i, p in enumerate(raw)]
