import time, requests
from typing import List, Dict

BASE = "https://api.semanticscholar.org/graph/v1/paper/search"

def find_reference_candidates(titles: List[str]) -> Dict[str, list]:
    results = {}
    for t in titles:
        try:
            r = requests.get(BASE, params={"query": t, "fields": "title,year,url,authors"}, timeout=15)
            if r.status_code == 200:
                js = r.json()
                results[t] = js.get("data", [])[:5]
            else:
                results[t] = []
        except Exception:
            results[t] = []
        time.sleep(0.2)
    return results
