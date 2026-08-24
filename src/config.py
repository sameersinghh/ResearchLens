from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
PAPERS_PATH = DATA_DIR / "papers.json"

# The original project uses the EMNLP 2016–2018 corpus.
DATASET_URL = "https://sbert.net/datasets/emnlp2016-2018.json"

DEFAULT_TOP_K = 8
MAX_TOP_K = 20
DEFAULT_MIN_SCORE = 0.05
