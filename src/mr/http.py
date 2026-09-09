"""One shared HTTP client with per-host pacing and retry."""

import threading
import time
from urllib.parse import urlsplit

import httpx

from mr import config

_last: dict[str, float] = {}
_lock = threading.Lock()
_client: httpx.Client | None = None


def client() -> httpx.Client:
    global _client
    if _client is None:
        _client = httpx.Client(headers={"User-Agent": config.USER_AGENT}, timeout=120, follow_redirects=True)
    return _client


def get(url: str, params: dict | None = None, retries: int = 5) -> httpx.Response:
    host = urlsplit(url).netloc
    delay = config.RATE.get(host, 0.2)
    for attempt in range(retries):
        with _lock:  # global per-host pacing, safe under a thread pool
            wait = _last.get(host, 0) + delay - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            _last[host] = time.monotonic()
        try:
            r = client().get(url, params=params)
        except httpx.HTTPError:
            if attempt == retries - 1:
                raise
            time.sleep(2**attempt)
            continue
        if r.status_code in (429, 500, 502, 503, 504):
            time.sleep(min(60, 2**attempt * 2))
            continue
        return r
    r.raise_for_status()
    return r
