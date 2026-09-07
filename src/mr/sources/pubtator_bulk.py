"""PubMed-wide relation graph from the PubTator3 bulk dump, kept in its own SQLite file (data/global.sqlite).

relation2pubtator3.gz rows: PMID <tab> predicate <tab> Type|ID <tab> Type|ID
Predicates are the semantic set (treat, cause, associate, stimulate, inhibit, ...).
Time slicing uses pmid_dates: exact dates for PMIDs we hold, interpolated from a
sample otherwise (PMIDs are assigned roughly in publication order).
"""

import bisect
import gzip
import json
import random
import sqlite3
from datetime import date

from mr import config, http

GLOBAL_DB = config.DATA_DIR / "global.sqlite"
BULK_URL = "https://ftp.ncbi.nlm.nih.gov/pub/lu/PubTator3/relation2pubtator3.gz"

SCHEMA = """
CREATE TABLE IF NOT EXISTS gentities (id INTEGER PRIMARY KEY, type TEXT, db_id TEXT, UNIQUE(type, db_id));
CREATE TABLE IF NOT EXISTS gpredicates (id INTEGER PRIMARY KEY, name TEXT UNIQUE);
CREATE TABLE IF NOT EXISTS grelations (pmid INTEGER, pred INTEGER, s INTEGER, o INTEGER);
CREATE TABLE IF NOT EXISTS pmid_dates (pmid INTEGER PRIMARY KEY, pub_date TEXT, exact INTEGER);
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT);
"""


def connect() -> sqlite3.Connection:
    GLOBAL_DB.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(GLOBAL_DB)
    con.executescript(SCHEMA)
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA synchronous=OFF")
    con.execute("PRAGMA cache_size=-500000")
    return con


def _split(tok: str) -> tuple[str, str]:
    t, _, i = tok.partition("|")
    if i.startswith("MESH:"):
        i = i[5:]
    return t.lower(), i


def load_relations(con, path=None, progress=None) -> int:
    path = path or config.CACHE_DIR / "relation2pubtator3.gz"
    if not path.exists():
        r = http.get(BULK_URL)
        r.raise_for_status()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(r.content)
    con.execute("DELETE FROM grelations")
    ents: dict[tuple[str, str], int] = {(r[1], r[2]): r[0] for r in con.execute("SELECT id, type, db_id FROM gentities")}
    preds: dict[str, int] = {r[1]: r[0] for r in con.execute("SELECT id, name FROM gpredicates")}
    new_ents: list[tuple[int, str, str]] = []
    batch: list[tuple[int, int, int, int]] = []
    n = 0

    def ent(tok: str) -> int:
        key = _split(tok)
        e = ents.get(key)
        if e is None:
            e = ents[key] = len(ents) + 1
            new_ents.append((e, key[0], key[1]))
        return e

    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 4:
                continue
            pmid, pred, s, o = parts[:4]
            pid = preds.get(pred)
            if pid is None:
                pid = preds[pred] = len(preds) + 1
                con.execute("INSERT OR IGNORE INTO gpredicates VALUES (?,?)", (pid, pred))
            batch.append((int(pmid), pid, ent(s), ent(o)))
            n += 1
            if len(batch) >= 200_000:
                con.executemany("INSERT INTO grelations VALUES (?,?,?,?)", batch)
                if new_ents:
                    con.executemany("INSERT OR IGNORE INTO gentities VALUES (?,?,?)", new_ents)
                    new_ents.clear()
                batch.clear()
                con.commit()
                if progress:
                    progress(n)
    if batch:
        con.executemany("INSERT INTO grelations VALUES (?,?,?,?)", batch)
    if new_ents:
        con.executemany("INSERT OR IGNORE INTO gentities VALUES (?,?,?)", new_ents)
    con.commit()
    con.execute("CREATE INDEX IF NOT EXISTS grel_s ON grelations(s)")
    con.execute("CREATE INDEX IF NOT EXISTS grel_o ON grelations(o)")
    con.execute("CREATE INDEX IF NOT EXISTS grel_pmid ON grelations(pmid)")
    con.execute("INSERT OR REPLACE INTO meta VALUES ('relations_loaded', ?)", (date.today().isoformat(),))
    con.commit()
    return n


# --- PMID -> date -----------------------------------------------------------

def sample_dates(con, n_samples: int = 3000, seed: int = 0, progress=None) -> int:
    """Fetch exact dates for a spread of PMIDs from Europe PMC, for interpolation."""
    lo, hi = con.execute("SELECT min(pmid), max(pmid) FROM grelations").fetchone()
    if not hi:
        raise RuntimeError("load relations first")
    rng = random.Random(seed)
    pmids = sorted(set(rng.randrange(lo, hi + 1) for _ in range(n_samples)) | {lo, hi})
    have = {r[0] for r in con.execute("SELECT pmid FROM pmid_dates WHERE exact=1")}
    todo = [p for p in pmids if p not in have]
    got = 0
    for i in range(0, len(todo), 50):
        chunk = todo[i : i + 50]
        q = " OR ".join(f"EXT_ID:{p}" for p in chunk) + " AND SRC:MED"
        r = http.get(f"{config.EPMC_REST}/search", params={"query": q, "format": "json", "resultType": "lite", "pageSize": 100})
        if r.status_code != 200:
            continue
        rows = [(int(x["pmid"]), x.get("firstPublicationDate"), 1) for x in r.json().get("resultList", {}).get("result", []) if x.get("pmid") and x.get("firstPublicationDate")]
        con.executemany("INSERT OR REPLACE INTO pmid_dates VALUES (?,?,?)", rows)
        got += len(rows)
        con.commit()
        if progress:
            progress(i + len(chunk), len(todo))
    return got


def import_exact_dates(con, main_con) -> int:
    rows = [(int(r[0]), r[1], 1) for r in main_con.execute("SELECT pmid, pub_date FROM papers WHERE pmid IS NOT NULL AND pub_date IS NOT NULL")]
    con.executemany("INSERT OR REPLACE INTO pmid_dates VALUES (?,?,?)", rows)
    con.commit()
    return len(rows)


class DateLookup:
    """PMID -> date. Exact where known; otherwise interpolated over a monotone chain of per-bucket
    medians, which is robust to back-catalogue records (old papers with new PMIDs) and mis-dated rows."""

    def __init__(self, con, bucket: int = 60):
        pts = con.execute("SELECT pmid, pub_date FROM pmid_dates WHERE exact=1 ORDER BY pmid").fetchall()
        self.exact = {p: d for p, d in pts}
        self.xs, self.ys = chain_from_points(pts, bucket)

    def __call__(self, pmid: int) -> str | None:
        d = self.exact.get(pmid)
        if d:
            return d
        if not self.xs:
            return None
        i = bisect.bisect_left(self.xs, pmid)
        if i == 0:
            return date.fromordinal(self.ys[0]).isoformat()
        if i >= len(self.xs):
            return date.fromordinal(self.ys[-1]).isoformat()
        x0, x1, y0, y1 = self.xs[i - 1], self.xs[i], self.ys[i - 1], self.ys[i]
        y = y0 + (y1 - y0) * (pmid - x0) / (x1 - x0)
        return date.fromordinal(round(y)).isoformat()


def chain_from_points(pts: list[tuple[int, str]], bucket: int) -> tuple[list[int], list[int]]:
    """Group consecutive PMIDs into buckets, take the median (pmid, date) per bucket, then keep the
    longest non-decreasing run via a running maximum over the medians (outliers cannot poison medians)."""
    bucket = max(1, min(bucket, len(pts) // 20))  # tiny point sets: no bucketing
    xs: list[int] = []
    ys: list[int] = []
    for i in range(0, len(pts), bucket):
        chunk = pts[i : i + bucket]
        if len(chunk) < bucket // 2 and xs:
            continue
        ords = sorted(date.fromisoformat(d).toordinal() for _, d in chunk)
        pm = sorted(p for p, _ in chunk)
        xs.append(pm[len(pm) // 2])
        ys.append(ords[len(ords) // 2])
    # enforce monotone non-decreasing with a running max (isotonic-lite)
    best = 0
    out_x: list[int] = []
    out_y: list[int] = []
    for x, y in zip(xs, ys):
        if y < best:
            continue
        best = y
        out_x.append(x)
        out_y.append(y)
    return out_x, out_y


def materialise_dates(con, progress=None) -> int:
    """Fill pmid_dates for every PMID in grelations (interpolated where not exact)."""
    lk = DateLookup(con)
    pmids = [r[0] for r in con.execute("SELECT DISTINCT pmid FROM grelations")]
    rows = []
    n = 0
    for p in pmids:
        if p in lk.exact:
            continue
        d = lk(p)
        if d:
            rows.append((p, d, 0))
        if len(rows) >= 100_000:
            con.executemany("INSERT OR REPLACE INTO pmid_dates VALUES (?,?,?)", rows)
            n += len(rows)
            rows.clear()
            con.commit()
            if progress:
                progress(n, len(pmids))
    if rows:
        con.executemany("INSERT OR REPLACE INTO pmid_dates VALUES (?,?,?)", rows)
        n += len(rows)
    con.commit()
    return n


# --- dated relation table for fast time slicing ---------------------------

def build_dated(con, progress=None) -> int:
    """grel_dated(pmid, d, pred, s, o): d = days since epoch (julianday - 2440587.5), indexed on (s,d) and (o,d).
    Also entity_year(entity, year, n): relation-mentions per entity per year, for instant popularity at a cutoff."""
    con.execute("DROP TABLE IF EXISTS grel_dated")
    con.execute("""CREATE TABLE grel_dated AS
                   SELECT r.pmid, CAST(julianday(pd.pub_date) - 2440587.5 AS INTEGER) d, r.pred, r.s, r.o
                   FROM grelations r JOIN pmid_dates pd ON pd.pmid = r.pmid""")
    n = con.execute("SELECT count(*) FROM grel_dated").fetchone()[0]
    if progress:
        progress("rows", n)
    # covering, pre-grouped: for a fixed s the rows come out ordered by o, so GROUP BY o needs no sort
    con.execute("CREATE INDEX IF NOT EXISTS grd_sod ON grel_dated(s, o, d, pmid)")
    con.execute("CREATE INDEX IF NOT EXISTS grd_osd ON grel_dated(o, s, d, pmid)")
    if progress:
        progress("indexed", n)
    con.execute("DROP TABLE IF EXISTS entity_year")
    con.execute("""CREATE TABLE entity_year AS
                   SELECT e, CAST(strftime('%Y', d * 86400, 'unixepoch') AS INTEGER) year, count(*) n FROM (
                     SELECT s e, d FROM grel_dated UNION ALL SELECT o e, d FROM grel_dated) GROUP BY e, year""")
    con.execute("CREATE INDEX IF NOT EXISTS ey_e ON entity_year(e, year)")
    con.execute("CREATE INDEX IF NOT EXISTS pd_date ON pmid_dates(pub_date)")
    con.execute("INSERT OR REPLACE INTO meta VALUES ('dated_built', ?)", (date.today().isoformat(),))
    con.commit()
    return n


def days(cutoff: str) -> int:
    return date.fromisoformat(cutoff).toordinal() - date(1970, 1, 1).toordinal()


def stats(con) -> dict:
    one = lambda q: con.execute(q).fetchone()[0]  # noqa: E731
    return {
        "relations": one("SELECT count(*) FROM grelations"),
        "entities": one("SELECT count(*) FROM gentities"),
        "predicates": {r[0]: r[1] for r in con.execute("SELECT p.name, count(*) FROM grelations r JOIN gpredicates p ON p.id=r.pred GROUP BY p.name ORDER BY 2 DESC")},
        "pmids_dated_exact": one("SELECT count(*) FROM pmid_dates WHERE exact=1"),
        "pmids_dated_total": one("SELECT count(*) FROM pmid_dates"),
        "meta": dict(con.execute("SELECT key, value FROM meta").fetchall()),
    }
