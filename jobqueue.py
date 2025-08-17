# -*- coding: utf-8 -*-
import threading, time, uuid
from typing import Dict, Any, Optional, Callable
from image_gen import generate_image

_jobs: Dict[str, Dict[str, Any]] = {}
_lock = threading.RLock()

def submit_image_job(kwargs: dict) -> str:
    job_id = str(uuid.uuid4())
    rec = {"id": job_id, "status": "queued", "progress": 0, "result": None, "error": None}
    with _lock:
        _jobs[job_id] = rec
    t = threading.Thread(target=_worker, args=(job_id, kwargs), daemon=True)
    t.start()
    return job_id

def _worker(job_id: str, kwargs: dict):
    try:
        _set(job_id, status="running", progress=5)
        # simulate progress
        for p in (15, 35, 55, 75):
            time.sleep(0.4)
            _set(job_id, progress=p)
        fpath = generate_image(**kwargs)
        _set(job_id, progress=100, status="done", result=fpath)
    except Exception as e:
        _set(job_id, status="error", error=str(e))

def _set(job_id: str, **fields):
    with _lock:
        if job_id in _jobs:
            _jobs[job_id].update(fields)

def get_job(job_id: str) -> Optional[Dict[str, Any]]:
    with _lock:
        return _jobs.get(job_id)
