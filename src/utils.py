import re
from typing import Any

STOPWORDS = {
    "the","and","for","with","that","this","from","into","using","are","was","were",
    "have","has","had","been","their","there","which","will","would","about","than",
    "then","they","them","these","those","such","also","can","may","our","you","your",
    "its","not","but","between","through","over","under","based","new","use","used",
}

def clean_text(value: Any) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()

def paper_text(paper: dict) -> str:
    title = clean_text(paper.get("title"))
    abstract = clean_text(paper.get("abstract"))
    return f"{title}. {abstract}".strip()

def get_authors(paper: dict) -> list[str]:
    raw = paper.get("authors", paper.get("author", []))
    if isinstance(raw, str):
        return [clean_text(x) for x in re.split(r";|,|\band\b", raw) if clean_text(x)]
    result = []
    if isinstance(raw, list):
        for author in raw:
            if isinstance(author, dict):
                name = author.get("name") or " ".join(
                    x for x in [author.get("first"), author.get("last")] if x
                )
            else:
                name = author
            if clean_text(name):
                result.append(clean_text(name))
    return result

def authors_text(paper: dict) -> str:
    authors = get_authors(paper)
    return ", ".join(authors)

def paper_url(paper: dict) -> str:
    return clean_text(paper.get("url") or paper.get("acl_url") or paper.get("link"))

def tokenize(text: str) -> list[str]:
    return [
        t.lower()
        for t in re.findall(r"[A-Za-z][A-Za-z0-9-]{2,}", text)
        if t.lower() not in STOPWORDS
    ]

def build_query(mode: str, title: str, abstract: str) -> str:
    if mode == "Paper title":
        return clean_text(title)
    if mode == "Title + abstract":
        return f"{clean_text(title)} [SEP] {clean_text(abstract)}".strip()
    return clean_text(title)

def validate_query(query: str) -> tuple[bool, str]:
    q = clean_text(query)
    if len(q) < 12:
        return False, "Please enter a little more detail — at least a short sentence or paper title."
    if len(q) > 12000:
        return False, "Please keep the input below 12,000 characters."
    return True, ""
