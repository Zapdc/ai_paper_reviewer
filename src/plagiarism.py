import requests
import time
import numpy as np
import faiss
from typing import List, Dict
from sentence_transformers import SentenceTransformer
import os
import re

class OnlinePlagiarismIndex:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.docs = []

    def _short_query(self, text: str, max_len: int = 200) -> str:
        # Take first sentence as query or trim to max_len
        sentences = re.split(r'[.!?]', text)
        if sentences:
            q = sentences[0]
        else:
            q = text[:max_len]
        return q.strip()[:max_len]

    def _search_semantic_scholar(self, query: str, limit: int = 20) -> List[Dict]:
        """
        Search Semantic Scholar API for related papers with retry/backoff.
        """
        url = "https://api.semanticscholar.org/graph/v1/paper/search"
        params = {"query": query, "limit": limit, "fields": "title,abstract,url"}
        headers = {}
        if os.getenv("S2_API_KEY"):
            headers["x-api-key"] = os.getenv("S2_API_KEY")

        for attempt in range(3):  # retry up to 3 times
            r = requests.get(url, params=params, headers=headers, timeout=30)
            if r.status_code == 429:  # Too Many Requests
                wait_time = 2 ** attempt
                time.sleep(wait_time)
                continue
            r.raise_for_status()
            return r.json().get("data", [])
        return []

    def build_from_text(self, text: str, limit: int = 20):
        """
        Fetch candidate papers for the query and build FAISS index.
        """
        query_text = self._short_query(text)
        papers = self._search_semantic_scholar(query_text, limit=limit)
        texts, self.docs = [], []
        for p in papers:
            abstract = p.get("abstract") or ""
            if not abstract.strip():
                continue
            texts.append(abstract)
            self.docs.append({"title": p.get("title"), "url": p.get("url")})
        if not texts:
            self.index = None
            return
        embs = self.model.encode(texts, normalize_embeddings=True, convert_to_numpy=True)
        d = embs.shape[1]
        self.index = faiss.IndexFlatIP(d)
        self.index.add(embs.astype(np.float32))

    def query_online(self, text: str, top_k: int = 5) -> List[Dict]:
        """
        Compare input text against indexed papers from Semantic Scholar.
        """
        if self.index is None:
            return []
        q_emb = self.model.encode([text], normalize_embeddings=True, convert_to_numpy=True).astype(np.float32)
        scores, idxs = self.index.search(q_emb, top_k)
        out = []
        for score, idx in zip(scores[0], idxs[0]):
            if idx == -1:
                continue
            out.append({
                "title": self.docs[idx]["title"],
                "url": self.docs[idx]["url"],
                "score": float(score)
            })
        return out
