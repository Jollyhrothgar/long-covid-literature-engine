"""Passage index for question answering: chunks + FTS5 (BM25) + sqlite-vec dense embeddings, hybrid search.

Lives in data/index.sqlite; the corpus database is attached read-only as `mr` for metadata and filters.
"""

import json
import os
import re
import sqlite3
import time
from dataclasses import dataclass, field
from pathlib import Path

import sqlite_vec

from mr import config, db, text

INDEX_DB = config.DATA_DIR / "index.sqlite"
EMBED_MODEL = "nomic-ai/nomic-embed-text-v1.5"
EMBED_DIM = 768
DOC_PREFIX = "search_document: "
QUERY_PREFIX = "search_query: "
RRF_K = 60

SCHEMA = f"""
CREATE TABLE IF NOT EXISTS chunks (
  id INTEGER PRIMARY KEY, paper_id INTEGER NOT NULL, kind TEXT NOT NULL,  -- abstract | body
  section TEXT, ord INTEGER, text TEXT NOT NULL, embedded INTEGER DEFAULT 0);
CREATE INDEX IF NOT EXISTS chunks_paper ON chunks(paper_id, kind);
CREATE INDEX IF NOT EXISTS chunks_embedded ON chunks(embedded, kind, id);
CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(text, section, content='chunks', content_rowid='id', tokenize='porter unicode61');
CREATE TRIGGER IF NOT EXISTS chunks_ai AFTER INSERT ON chunks BEGIN
  INSERT INTO chunks_fts(rowid, text, section) VALUES (new.id, new.text, new.section); END;
CREATE TRIGGER IF NOT EXISTS chunks_ad AFTER DELETE ON chunks BEGIN
  INSERT INTO chunks_fts(chunks_fts, rowid, text, section) VALUES ('delete', old.id, old.text, old.section); END;
CREATE TABLE IF NOT EXISTS indexed (paper_id INTEGER PRIMARY KEY, abstract INTEGER DEFAULT 0, body INTEGER DEFAULT 0, when_ TEXT);
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT);
CREATE VIRTUAL TABLE IF NOT EXISTS vec_chunks USING vec0(chunk_id INTEGER PRIMARY KEY, embedding float[{EMBED_DIM}] distance_metric=cosine);
"""


def connect(path: Path = INDEX_DB, corpus: Path = config.DB_PATH) -> sqlite3.Connection:
    con = sqlite3.connect(f"file:{path}", uri=True)  # uri mode so the corpus can be attached read-only
    con.row_factory = sqlite3.Row
    con.enable_load_extension(True)
    sqlite_vec.load(con)
    con.enable_load_extension(False)
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA busy_timeout=60000")
    con.executescript(SCHEMA)
    if corpus is not None:
        con.execute("ATTACH DATABASE ? AS mr", (f"file:{corpus}?mode=ro",))
    return con


# --- building ----------------------------------------------------------------

def build(con, tier: int | None = None, conditions: list[str] | None = None, body: bool = True, limit: int | None = None, progress=None) -> dict:
    """Chunk every in-scope paper: one abstract chunk each, body chunks where full text is on disk."""
    rows = _papers(con, tier, conditions, limit)
    stats = {"papers": len(rows), "abstract": 0, "body": 0, "body_chunks": 0, "no_body": 0}
    for i, p in enumerate(rows, 1):
        done = con.execute("SELECT abstract, body FROM indexed WHERE paper_id=?", (p["id"],)).fetchone()
        did_a = done["abstract"] if done else 0
        did_b = done["body"] if done else 0
        if not did_a:
            c = text.abstract_chunk(p["title"], p["abstract"])
            if c:
                con.execute("INSERT INTO chunks(paper_id, kind, section, ord, text) VALUES (?,?,?,?,?)", (p["id"], "abstract", "abstract", 0, c))
                stats["abstract"] += 1
            did_a = 1
        if body and not did_b and p["ft_path"]:
            path = config.DATA_DIR / p["ft_path"]
            chunks = text.body_chunks(path) if path.exists() else []
            for k, (sec, c) in enumerate(chunks):
                con.execute("INSERT INTO chunks(paper_id, kind, section, ord, text) VALUES (?,?,?,?,?)", (p["id"], "body", sec, k, c))
            stats["body" if chunks else "no_body"] += 1
            stats["body_chunks"] += len(chunks)
            did_b = 1
        con.execute("INSERT OR REPLACE INTO indexed VALUES (?,?,?,?)", (p["id"], did_a, did_b, db.now()))
        if i % 2000 == 0:
            con.commit()
            if progress:
                progress(i, len(rows), stats)
    con.commit()
    return stats


def _papers(con, tier, conditions, limit):
    sql = """SELECT DISTINCT p.id, p.title, p.abstract, f.path AS ft_path, c.tier
             FROM mr.papers p JOIN mr.paper_conditions pc ON pc.paper_id=p.id JOIN mr.conditions c ON c.key=pc.condition_key
             LEFT JOIN mr.fulltext f ON f.paper_id=p.id WHERE 1=1"""
    args: list = []
    if conditions:
        sql += f" AND c.key IN ({','.join('?' * len(conditions))})"
        args += conditions
    if tier is not None:
        sql += " AND c.tier <= ?"
        args.append(tier)
    sql += " ORDER BY c.tier, p.pub_date DESC"
    if limit:
        sql += f" LIMIT {int(limit)}"
    return con.execute(sql, args).fetchall()


# --- embedding ---------------------------------------------------------------

class Embedder:
    """sentence-transformers wrapper; loads lazily, prefers Apple MPS."""

    def __init__(self, model: str = EMBED_MODEL, max_seq: int = 512):
        self.name, self.max_seq, self._m = model, max_seq, None

    @property
    def model(self):
        if self._m is None:
            import torch
            from sentence_transformers import SentenceTransformer

            device = "mps" if torch.backends.mps.is_available() else ("cuda" if torch.cuda.is_available() else "cpu")
            try:  # use the local HF cache without a network round-trip; fall back to downloading
                os.environ["HF_HUB_OFFLINE"] = "1"
                self._m = SentenceTransformer(self.name, device=device, trust_remote_code=True)
            except Exception:
                os.environ.pop("HF_HUB_OFFLINE", None)
                self._m = SentenceTransformer(self.name, device=device, trust_remote_code=True)
            self._m.max_seq_length = self.max_seq
            if device != "cpu":
                self._m.half()
        return self._m

    def docs(self, texts: list[str], batch_size: int = 32):
        return self.model.encode([DOC_PREFIX + t for t in texts], batch_size=batch_size, normalize_embeddings=True)

    def query(self, q: str):
        return self.model.encode([QUERY_PREFIX + q], normalize_embeddings=True)[0]


def _check_model(con, name: str):
    cur = con.execute("SELECT value FROM meta WHERE key='embed_model'").fetchone()
    if cur and cur["value"] != name:
        raise SystemExit(f"index was embedded with {cur['value']}, refusing to mix in {name}")
    if not cur:
        con.execute("INSERT INTO meta VALUES ('embed_model', ?)", (name,))
        con.commit()


def gpu_busy() -> bool:
    """True while another large model (the hourly personal-feed gemma3) sits on the GPU; MPS work then fails with
    Metal out-of-memory errors that silently corrupt embeddings."""
    import subprocess

    try:
        outp = subprocess.run(["ollama", "ps"], capture_output=True, text=True, timeout=10).stdout
    except Exception:
        return False
    total = 0.0
    for line in outp.splitlines()[1:]:
        m = re.search(r"(\d+(?:\.\d+)?)\s*(GB|MB)", line)
        if m:
            total += float(m.group(1)) * (1 if m.group(2) == "GB" else 0.001)
    return total > 4


def _stderr_size() -> int | None:
    try:
        st = os.fstat(2)
        return st.st_size if os.path.isfile(f"/dev/fd/2") or st.st_size else None
    except OSError:
        return None


def embed_batch(embedder: Embedder, texts: list[str], check: int = 4, tries: int = 6, wait=None):
    """Encode a batch and verify it: Metal OOM errors (logged to stderr, not raised) corrupt about half the vectors in an
    affected batch, so re-encode a few items on their own and redo the batch when they disagree."""
    import numpy as np

    wait = wait or (lambda: time.sleep(20))
    for attempt in range(tries):
        while gpu_busy():
            wait()
        before = _stderr_size()
        vecs = embedder.docs(texts, batch_size=32).astype(np.float32)
        after = _stderr_size()
        if before is not None and after is not None and after > before:
            wait()
            continue
        if check and len(texts) > 1:
            idx = list(range(0, len(texts), max(1, len(texts) // check)))[:check]
            again = embedder.docs([texts[i] for i in idx], batch_size=32).astype(np.float32)
            if min(float(vecs[i] @ a) for i, a in zip(idx, again)) < 0.98:
                wait()
                continue
        return vecs
    raise RuntimeError(f"embedding batch failed verification {tries} times")


def embed(con, embedder: Embedder | None = None, kinds: tuple[str, ...] = ("abstract", "body"), batch: int = 64, limit: int | None = None, progress=None, check: int = 4) -> int:
    """Embed chunks not yet in vec_chunks, abstracts first. Resumable; commits per batch; each batch verified (embed_batch)."""
    embedder = embedder or Embedder()
    _check_model(con, embedder.name)
    n = 0
    t0 = time.time()
    for kind in kinds:  # one kind at a time so the (embedded, kind, id) index serves the ordered scan without a sort
        while True:
            rows = con.execute(
                """SELECT c.id, c.kind, c.section, c.text, p.title
                   FROM (SELECT id FROM chunks WHERE embedded=0 AND kind=? ORDER BY id LIMIT ?) x
                   JOIN chunks c ON c.id=x.id JOIN mr.papers p ON p.id=c.paper_id ORDER BY c.id""",
                (kind, batch),
            ).fetchall()
            if not rows:
                break
            texts = [r["text"] if r["kind"] == "abstract" else f"{r['title'] or ''} | {r['section'] or ''}\n{r['text']}" for r in rows]
            vecs = embed_batch(embedder, texts, check=check)
            con.executemany("DELETE FROM vec_chunks WHERE chunk_id=?", [(r["id"],) for r in rows])  # vec0 has no upsert
            con.executemany("INSERT INTO vec_chunks(chunk_id, embedding) VALUES (?,?)", [(r["id"], v.tobytes()) for r, v in zip(rows, vecs)])
            con.executemany("UPDATE chunks SET embedded=1 WHERE id=?", [(r["id"],) for r in rows])
            con.commit()
            n += len(rows)
            if progress and n % (batch * 10) < batch:
                progress(n, time.time() - t0)
            if limit and n >= limit:
                return n
    return n


def verify(con, embedder: Embedder | None = None, sample: int = 300, kind: str | None = None) -> dict:
    """Re-embed a random sample of stored chunks and report how many disagree with what is stored."""
    import numpy as np

    embedder = embedder or Embedder()
    where = "c.embedded=1" + (" AND c.kind=?" if kind else "")
    rows = con.execute(f"""SELECT c.id, c.kind, c.section, c.text, p.title FROM chunks c JOIN mr.papers p ON p.id=c.paper_id
                           WHERE {where} ORDER BY random() LIMIT ?""", ((kind,) if kind else ()) + (sample,)).fetchall()
    texts = [r["text"] if r["kind"] == "abstract" else f"{r['title'] or ''} | {r['section'] or ''}\n{r['text']}" for r in rows]
    fresh = embed_batch(embedder, texts) if rows else []
    bad = []
    for r, v in zip(rows, fresh):
        stored = con.execute("SELECT embedding FROM vec_chunks WHERE chunk_id=?", (r["id"],)).fetchone()
        if stored is None or float(np.frombuffer(stored[0], dtype=np.float32) @ v) < 0.98:
            bad.append(r["id"])
    return {"sampled": len(rows), "bad": len(bad), "bad_ids": bad[:20]}


# --- search ------------------------------------------------------------------

STOP = set("""a an and are as at be by for from has have how in is it of on or that the to was were what when where which who why with
does do did can could should would may might than then this these those there their its into about between after before during
patients patient study studies""".split())


def fts_query(q: str) -> str:
    toks = [t for t in re.findall(r"[a-z0-9][a-z0-9\-']*[a-z0-9]|[a-z0-9]", q.lower()) if t not in STOP and len(t) > 1]
    return " OR ".join(f'"{t}"' for t in dict.fromkeys(toks)) if toks else '""'


@dataclass
class Hit:
    chunk_id: int
    paper_id: int
    kind: str
    section: str
    text: str
    score: float = 0.0
    dense_rank: int | None = None
    bm25_rank: int | None = None
    meta: dict = field(default_factory=dict)


def search(con, q: str, k: int = 12, kinds: tuple[str, ...] | None = None, conditions: list[str] | None = None,
           since: str | None = None, until: str | None = None, dense: bool = True, embedder: Embedder | None = None,
           n_cand: int = 200, per_paper: int = 2) -> list[Hit]:
    """Hybrid retrieval: BM25 over FTS5 and cosine KNN over sqlite-vec, fused by reciprocal rank; then paper-level filters."""
    hits: dict[int, Hit] = {}

    def add(rows, attr):
        for rank, r in enumerate(rows, 1):
            h = hits.get(r["id"]) or Hit(r["id"], r["paper_id"], r["kind"], r["section"] or "", r["text"])
            setattr(h, attr, rank)
            h.score += 1.0 / (RRF_K + rank)
            hits[h.chunk_id] = h

    kind_sql = f" AND c.kind IN ({','.join('?' * len(kinds))})" if kinds else ""
    kind_args = list(kinds) if kinds else []
    add(con.execute(
        f"""SELECT c.id, c.paper_id, c.kind, c.section, c.text FROM chunks_fts f JOIN chunks c ON c.id=f.rowid
            WHERE chunks_fts MATCH ?{kind_sql} ORDER BY bm25(chunks_fts, 1.0, 0.3) LIMIT ?""",
        (fts_query(q), *kind_args, n_cand)).fetchall(), "bm25_rank")
    if dense and con.execute("SELECT count(*) FROM chunks WHERE embedded=1 LIMIT 1").fetchone()[0]:
        import numpy as np

        qv = (embedder or Embedder()).query(q).astype(np.float32).tobytes()
        add(con.execute(
            f"""SELECT c.id, c.paper_id, c.kind, c.section, c.text, v.distance FROM vec_chunks v JOIN chunks c ON c.id=v.chunk_id
                WHERE v.embedding MATCH ? AND k=?{kind_sql} ORDER BY v.distance""",
            (qv, n_cand * (3 if kinds else 1), *kind_args)).fetchall(), "dense_rank")

    ranked = sorted(hits.values(), key=lambda h: -h.score)
    meta = _meta(con, {h.paper_id for h in ranked})
    out: list[Hit] = []
    seen: dict[int, int] = {}
    for h in ranked:
        m = meta.get(h.paper_id)
        if not m:
            continue
        if conditions and not (set(conditions) & set(m["conditions"])):
            continue
        if since and (m["pub_date"] or "") < since:
            continue
        if until and (m["pub_date"] or "9999") > until:
            continue
        if seen.get(h.paper_id, 0) >= per_paper:
            continue
        seen[h.paper_id] = seen.get(h.paper_id, 0) + 1
        h.meta = m
        out.append(h)
        if len(out) >= k:
            break
    return out


def _meta(con, paper_ids: set[int]) -> dict[int, dict]:
    if not paper_ids:
        return {}
    ids = list(paper_ids)
    out: dict[int, dict] = {}
    for i in range(0, len(ids), 500):
        part = ids[i : i + 500]
        ph = ",".join("?" * len(part))
        for r in con.execute(
            f"""SELECT p.id, p.pmid, p.pmcid, p.epmc_id, p.doi, p.title, p.journal, p.pub_date, p.is_preprint, p.cited_by_count,
                       p.pub_types, (SELECT group_concat(condition_key) FROM mr.paper_conditions pc WHERE pc.paper_id=p.id) conds,
                       (p.fulltext_status='done') has_fulltext
                FROM mr.papers p WHERE p.id IN ({ph})""", part):
            d = dict(r)
            d["conditions"] = sorted(set((d.pop("conds") or "").split(",")) - {""})
            out[d["id"]] = d
    return out


def stats(con) -> dict:
    row = con.execute("SELECT count(*) n, sum(kind='abstract') a, sum(kind='body') b, sum(embedded) e FROM chunks").fetchone()
    papers = con.execute("SELECT count(*) n, sum(body) b FROM indexed").fetchone()
    model = con.execute("SELECT value FROM meta WHERE key='embed_model'").fetchone()
    return {"chunks": row["n"], "abstract_chunks": row["a"], "body_chunks": row["b"], "embedded": row["e"],
            "papers": papers["n"], "papers_with_body": papers["b"], "embed_model": model["value"] if model else None}


# --- rendering ---------------------------------------------------------------

def cite(m: dict) -> str:
    if m.get("pmid"):
        return f"PMID:{m['pmid']}"
    return m.get("epmc_id") or (f"doi:{m['doi']}" if m.get("doi") else f"paper:{m['id']}")


def to_markdown(q: str, hits: list[Hit]) -> str:
    lines = [f"# Passages for: {q}", ""]
    for i, h in enumerate(hits, 1):
        m = h.meta
        flags = " **preprint**" if m.get("is_preprint") else ""
        lines.append(f"## [{i}] {cite(m)} ({(m.get('pub_date') or '')[:4]}){flags} {m.get('title') or ''}")
        venue = m.get('journal') or ('preprint server' if m.get('is_preprint') else 'unknown venue')
        where = h.kind if h.kind == 'abstract' else f"full text: {h.section or ''}"
        lines.append(f"*{venue}* · {', '.join(m.get('conditions') or [])} · {where}"
                     f" · bm25 #{h.bm25_rank or '-'} dense #{h.dense_rank or '-'}")
        lines.append("")
        lines.append(h.text)
        lines.append("")
    return "\n".join(lines)


def to_json(hits: list[Hit]) -> str:
    return json.dumps([{"n": i, "cite": cite(h.meta), **h.meta, "kind": h.kind, "section": h.section, "text": h.text,
                        "score": round(h.score, 5), "bm25_rank": h.bm25_rank, "dense_rank": h.dense_rank}
                       for i, h in enumerate(hits, 1)], indent=1)
