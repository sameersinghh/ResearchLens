# ResearchLens

**Fast, user-friendly research paper discovery for Streamlit Cloud.**

ResearchLens refactors the original [Similar Research Paper Recommendation System](https://github.com/sameersinghh/Similar_research_paper_recommendation_system) without carrying over its expensive startup behavior.

## What changed

- One clear research-discovery screen instead of a prototype-style form.
- Three input modes: research idea, paper title, or title + abstract.
- Returns multiple ranked papers instead of only the first hit.
- No artificial `sleep()` delay.
- No model download is required for the default deployment.
- Cached TF-IDF index makes normal searches fast on Streamlit Cloud.
- Lightweight dependencies only in the default `requirements.txt`.
- Optional SPECTER dependencies are separated into `requirements-semantic.txt`.
- Saved-paper reading list using Streamlit session state.
- Responsive empty/loading/results states.
- No Plotly, PCA, FAISS, Docker, or extra UI components required for the core app.
- Clean separation between data, recommendation logic, and UI.

## Performance target

The default path is intentionally **fast-first**: it uses a cached TF-IDF index over the EMNLP 2016–2018 corpus. Ranking is local and does not make an API call per search.

A strict 20-second guarantee for a *cold* Streamlit Cloud instance cannot be promised for a transformer model because model download and environment startup are outside the query algorithm. If semantic SPECTER mode is added, keep it optional and warm/cache the model.

## Run

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The corpus is downloaded once when `data/papers.json` is absent and cached by Streamlit.

## Optional SPECTER mode

The original project uses `allenai-specter` and a precomputed `output.pt`. That approach is preserved as an optional path rather than a mandatory deployment dependency.

```bash
pip install -r requirements-semantic.txt
```

For production, precompute and commit the corpus embeddings rather than generating them during a user request.

## Deployment

Push this folder to GitHub and deploy `app.py` on Streamlit Community Cloud.

Use Python 3.12 if the deployment UI allows selecting a Python runtime. The default dependency set is intentionally CPU-friendly.

## Structure

```text
ResearchLens/
├── app.py
├── src/
│   ├── config.py
│   ├── data.py
│   ├── recommender.py
│   └── utils.py
├── components/
│   └── ui.py
├── scripts/
│   └── download_data.py
├── tests/
├── data/
├── .streamlit/config.toml
├── requirements.txt
├── requirements-semantic.txt
├── Dockerfile
└── README.md
```
