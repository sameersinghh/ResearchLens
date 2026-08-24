import json
from pathlib import Path
import requests

URL = "https://sbert.net/datasets/emnlp2016-2018.json"
OUT = Path(__file__).resolve().parents[1] / "data" / "papers.json"
OUT.parent.mkdir(exist_ok=True)
response = requests.get(URL, timeout=30)
response.raise_for_status()
OUT.write_text(json.dumps(response.json(), ensure_ascii=False), encoding="utf-8")
print(f"Saved {OUT}")
