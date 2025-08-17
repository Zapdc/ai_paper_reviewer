import os, requests
from typing import List, Dict

def _zotero_headers():
    key = os.getenv("ZOTERO_API_KEY")
    if not key:
        return {}
    return {"Zotero-API-Key": key}

def zotero_lookup_many(titles: List[str]) -> Dict[str, list]:
    out = {}
    user = os.getenv("ZOTERO_USER_ID")
    if not user:
        return {t: [] for t in titles}
    for t in titles:
        try:
            url = f"https://api.zotero.org/users/{user}/items"
            params = {"q": t, "qmode": "title", "format": "json"}
            r = requests.get(url, headers=_zotero_headers(), params=params, timeout=20)
            if r.status_code == 200:
                out[t] = r.json()
            else:
                out[t] = []
        except Exception:
            out[t] = []
    return out
