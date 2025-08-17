# -*- coding: utf-8 -*-
"""
Semantic search over modules/sections using Sentence-Transformers.
Model: all-MiniLM-L6-v2 (fast, ~384-dim).
"""
import os, json, threading
import numpy as np
from typing import List, Dict, Any, Tuple
from sentence_transformers import SentenceTransformer
from sklearn.neighbors import NearestNeighbors

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(APP_DIR, "data.json")

_lock = threading.RLock()
_model = None
_index = None
_corpus_meta: List[Dict[str, Any]] = []
_corpus_emb: np.ndarray = None

def _load_data() -> dict:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def _iter_corpus(data: dict):
    """Yield (text, meta)."""
    for m in data.get("modules", []):
        yield f"Modulo {m['id']}: {m['title']}", {"type":"module", "module_id": m["id"], "title": m["title"]}
        for i, s in enumerate(m.get("sections", [])):
            txt = " ".join([s.get("title",""), s.get("content",""), " ".join(s.get("bullets", []))]).strip()
            if txt:
                yield txt, {"type":"section", "module_id": m["id"], "section_index": i, "module_title": m["title"], "section_title": s.get("title","")}

def _ensure_index():
    global _model, _index, _corpus_meta, _corpus_emb
    with _lock:
        if _index is not None:
            return
        data = _load_data()
        items = list(_iter_corpus(data))
        texts = [it[0] for it in items]
        _corpus_meta = [it[1] for it in items]
        _model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        emb = _model.encode(texts, convert_to_numpy=True, normalize_embeddings=True, show_progress_bar=False)
        _corpus_emb = emb
        _index = NearestNeighbors(n_neighbors=8, metric="cosine").fit(emb)

def semantic_search(query: str, top_k: int = 8) -> List[Dict[str, Any]]:
    _ensure_index()
    qv = _model.encode([query], convert_to_numpy=True, normalize_embeddings=True)
    distances, idxs = _index.kneighbors(qv, n_neighbors=min(top_k, len(_corpus_meta)))
    idxs = idxs[0].tolist()
    d = distances[0].tolist()
    results = []
    for i, dist in zip(idxs, d):
        meta = _corpus_meta[i].copy()
        meta["score"] = float(1 - dist)  # cosine similarity = 1 - distance
        results.append(meta)
    return results
