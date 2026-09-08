"""Time-sliced evidence graphs with one shape: edges(s, o, d, pmid) + entity_year(e, year, n).

Two backends:
- global: PubMed-wide PubTator3 relations (data/global.sqlite, table grel_dated, ids = gentities).
- mesh:   co-occurrence of curated MeSH headings within local-corpus papers (data/mesh_graph.sqlite,
          table cooc, ids = local entities). This is the classic Swanson/Arrowsmith substrate.
Both expose entity refs 'db:db_id' so the harness scores them on one scoreboard.
"""

import json
import sqlite3
from datetime import date

from mr import config, db

MESH_DB = config.DATA_DIR / "mesh_graph.sqlite"
FIRST_LINK_K = 3  # first link = date of the k-th earliest linking doc, so one mis-tagged old paper cannot set the anchor


def days(cutoff: str) -> int:
    return date.fromisoformat(cutoff).toordinal() - date(1970, 1, 1).toordinal()


def min_days(main_con, condition_key: str) -> int:
    """Floor for edge dates when A is this condition (0 when the registry has no min_date)."""
    row = main_con.execute("SELECT min_date FROM conditions WHERE key=?", (condition_key,)).fetchone()
    return days(row[0]) if row and row[0] else 0


def _month(d: int) -> int:
    """days-since-epoch -> months-since-epoch (year*12 + month-1)."""
    dt = date.fromordinal(date(1970, 1, 1).toordinal() + d)
    return dt.year * 12 + dt.month - 1


def _kth_date(rows: list[tuple[int, int]], k: int = FIRST_LINK_K) -> str | None:
    """rows: (doc, d) ascending by d; returns the k-th date, or the last if fewer docs exist."""
    if not rows:
        return None
    d = rows[min(k, len(rows)) - 1][1]
    return date.fromordinal(date(1970, 1, 1).toordinal() + d).isoformat()


class Graph:
    table: str
    name: str

    def __init__(self, con: sqlite3.Connection):
        self.con = con

    def a_ids(self, main_con, condition_key: str) -> list[int]:
        raise NotImplementedError

    def ref(self, eid: int) -> str:
        raise NotImplementedError

    def types(self, ids: list[int]) -> dict[int, tuple[str, str]]:
        raise NotImplementedError

    def degree(self, eid: int, year: int) -> int:
        r = self.con.execute("SELECT coalesce(sum(n), 0) FROM entity_year WHERE e=? AND year < ?", (eid, year)).fetchone()
        return r[0] or 0

    def degrees(self, ids: list[int], year: int) -> dict[int, int]:
        out = {}
        for i in range(0, len(ids), 900):
            chunk = ids[i : i + 900]
            for e, n in self.con.execute(f"SELECT e, sum(n) FROM entity_year WHERE year < ? AND e IN ({','.join('?' * len(chunk))}) GROUP BY e", (year, *chunk)):
                out[e] = n
        return out

    def total_docs(self, cutoff: str) -> int:
        return self.con.execute("SELECT count(*) FROM doc_dates WHERE d < ?", (days(cutoff),)).fetchone()[0] or 1

    def neighbours(self, ids: list[int], cutoff: str, floor: int = 0) -> dict[int, int]:
        """entity -> distinct docs in [floor, cutoff) linking it (either direction) to any of ids."""
        if not ids:
            return {}
        ph = ",".join("?" * len(ids))
        dc = days(cutoff)
        q = f"""SELECT e, count(DISTINCT pmid) FROM (
                  SELECT o e, pmid FROM {self.table} WHERE s IN ({ph}) AND d >= ? AND d < ?
                  UNION ALL SELECT s e, pmid FROM {self.table} WHERE o IN ({ph}) AND d >= ? AND d < ?) GROUP BY e"""
        return {r[0]: r[1] for r in self.con.execute(q, (*ids, floor, dc, *ids, floor, dc))}

    _xcache: dict[tuple, list[tuple[int, int]]] = {}
    _xcache_size = 0
    XCACHE_MAX_TUPLES = 1_500_000  # ~100 MB; hub intermediates can hold 30k candidates each

    def pred_ids(self, names: tuple[str, ...]) -> tuple[int, ...]:
        return ()

    def x_links(self, x: int, cutoff: str, preds: tuple[int, ...] = ()) -> list[tuple[int, int]]:
        """[(c, n_docs)] for one intermediate before cutoff, optionally restricted to predicate ids;
        cached per process so methods sharing a cutoff reuse it."""
        key = (self.name, x, cutoff, preds)
        hit = Graph._xcache.get(key)
        if hit is not None:
            return hit
        dc = days(cutoff)
        pf = f" AND pred IN ({','.join('?' * len(preds))})" if preds else ""
        acc: dict[int, int] = {}
        for c, n in self.con.execute(f"SELECT o, count(DISTINCT pmid) FROM {self.table} WHERE s=? AND d<?{pf} GROUP BY o", (x, dc, *preds)):
            acc[c] = acc.get(c, 0) + n
        for c, n in self.con.execute(f"SELECT s, count(DISTINCT pmid) FROM {self.table} WHERE o=? AND d<?{pf} GROUP BY s", (x, dc, *preds)):
            acc[c] = acc.get(c, 0) + n
        rows = list(acc.items())
        if Graph._xcache_size + len(rows) > Graph.XCACHE_MAX_TUPLES:
            Graph._xcache.clear()
            Graph._xcache_size = 0
        Graph._xcache[key] = rows
        Graph._xcache_size += len(rows)
        return rows

    def paths(self, x_ids: list[int], cutoff: str, xw: dict[int, float] | None = None, preds: tuple[int, ...] = ()) -> dict[int, tuple[int, int, float]]:
        """c -> (n_x, sum_docs, weighted_sum) where weighted_sum = sum over x of xw[x] * log1p(n_docs).
        Aggregated incrementally so memory is three numbers per candidate, not a map per candidate."""
        import math
        out: dict[int, tuple[int, int, float]] = {}
        for x in x_ids:
            w = xw.get(x, 1.0) if xw else 1.0
            for c, n in self.x_links(x, cutoff, preds):
                nx, sn, ws = out.get(c, (0, 0, 0.0))
                out[c] = (nx + 1, sn + n, ws + w * math.log1p(n))
        return out

    def resolve_refs(self, refs: set[str]) -> list[int]:
        raise NotImplementedError

    def first_link(self, main_con, condition_key: str, refs: set[str], k: int = FIRST_LINK_K) -> str | None:
        """ISO date of the k-th earliest doc linking condition A to any of the target refs (k=1: the very first), or None."""
        raise NotImplementedError

    def intermediate_ok(self, ids: list[int]) -> set[int]:
        return set(ids)

    def drugs(self, ids: list[int]) -> set[int]:
        return set(ids)

    def popularity(self, year: int, min_n: int = 3) -> list[tuple[int, int]]:
        return self.con.execute("SELECT e, sum(n) n FROM entity_year WHERE year < ? GROUP BY e HAVING n >= ?", (year, min_n)).fetchall()


class GlobalGraph(Graph):
    name = "global"
    table = "grel_dated"
    _REF_DB = {"disease": "ncbi_mesh", "chemical": "ncbi_mesh", "gene": "ncbi_gene", "species": "ncbi_taxonomy"}

    def __init__(self):
        from mr.sources import pubtator_bulk as pb
        super().__init__(pb.connect())
        self.con.execute("CREATE VIEW IF NOT EXISTS doc_dates AS SELECT pmid, CAST(julianday(pub_date) - 2440587.5 AS INTEGER) d FROM pmid_dates")

    def a_ids(self, main_con, condition_key):
        keys = [condition_key] if isinstance(condition_key, str) else condition_key
        ids = []
        for k in keys:
            row = main_con.execute("SELECT mesh_id FROM conditions WHERE key=?", (k,)).fetchone()
            if row and row[0]:
                ids += [r[0] for r in self.con.execute("SELECT id FROM gentities WHERE type='disease' AND db_id=?", (row[0],))]
        return ids

    def types(self, ids):
        out = {}
        for i in range(0, len(ids), 900):
            chunk = ids[i : i + 900]
            for r in self.con.execute(f"SELECT id, type, db_id FROM gentities WHERE id IN ({','.join('?' * len(chunk))})", chunk):
                out[r[0]] = (r[1], r[2])
        return out

    def ref_of(self, t: tuple[str, str]) -> str:
        return f"{self._REF_DB.get(t[0], 'pubtator')}:{t[1]}"

    def pred_ids(self, names):
        rows = self.con.execute(f"SELECT id FROM gpredicates WHERE name IN ({','.join('?' * len(names))})", names).fetchall()
        return tuple(r[0] for r in rows)

    def total_docs(self, cutoff):
        return self.con.execute("SELECT count(*) FROM pmid_dates WHERE pub_date < ?", (cutoff,)).fetchone()[0] or 1

    def resolve_refs(self, refs):
        ids = []
        for ref in refs:
            dbn, dbid = ref.split(":", 1)
            ids += [r[0] for r in self.con.execute("SELECT id FROM gentities WHERE db_id=?", (dbid,))]
        return ids

    def first_link(self, main_con, condition_key, refs, k=FIRST_LINK_K):
        a = self.a_ids(main_con, condition_key)
        t = self.resolve_refs(refs)
        if not a or not t:
            return None
        pa, pt = ",".join("?" * len(a)), ",".join("?" * len(t))
        fl = min_days(main_con, condition_key)
        rows = self.con.execute(f"""SELECT DISTINCT pmid, d FROM (
              SELECT pmid, d FROM grel_dated WHERE s IN ({pa}) AND o IN ({pt}) AND d >= ?
              UNION ALL SELECT pmid, d FROM grel_dated WHERE o IN ({pa}) AND s IN ({pt}) AND d >= ?) ORDER BY d LIMIT ?""", (*a, *t, fl, *a, *t, fl, k)).fetchall()
        return _kth_date(rows, k)


class MeshGraph(Graph):
    """Co-occurrence of curated MeSH headings in local-corpus papers. A = the condition's paper set,
    so 'known' = headings already appearing in A's literature before the cutoff."""

    name = "mesh"
    table = "cooc"

    def __init__(self):
        MESH_DB.parent.mkdir(parents=True, exist_ok=True)
        con = sqlite3.connect(MESH_DB)
        con.execute("PRAGMA journal_mode=WAL")
        con.execute("PRAGMA cache_size=-400000")
        super().__init__(con)

    def a_ids(self, main_con, condition_key):
        return [-1]  # sentinel: neighbours() is overridden to use the paper set

    def a_papers(self, condition_key: str, cutoff: str, floor: int = 0) -> list[int]:
        return [r[0] for r in self.con.execute("SELECT paper_id FROM paper_cond WHERE condition_key=? AND d >= ? AND d < ?", (condition_key, floor, days(cutoff)))]

    def neighbours_of_condition(self, condition_key: str | list[str], cutoff: str, floor: int = 0) -> dict[int, int]:
        """entity -> papers of the condition(s) mentioning it, dated in [floor, cutoff). Uses the precomputed
        cond_entity_month table (month granularity) so large context conditions cost an indexed range scan."""
        keys = [condition_key] if isinstance(condition_key, str) else condition_key
        if not keys:
            return {}
        lo = _month(floor) if floor else 0
        hi = _month(days(cutoff))
        ph = ",".join("?" * len(keys))
        out: dict[int, int] = {}
        for e, n in self.con.execute(f"SELECT e, sum(n) FROM cond_entity_month WHERE condition_key IN ({ph}) AND m >= ? AND m < ? GROUP BY e", (*keys, lo, hi)):
            out[e] = n
        return out

    def types(self, ids):
        out = {}
        for i in range(0, len(ids), 900):
            chunk = ids[i : i + 900]
            for r in self.con.execute(f"SELECT id, type, db, db_id FROM entities WHERE id IN ({','.join('?' * len(chunk))})", chunk):
                out[r[0]] = (r[1], f"{r[2]}:{r[3]}")
        return out

    def ref_of(self, t: tuple[str, str]) -> str:
        return t[1]

    def drugs(self, ids: list[int]) -> set[int]:
        """Headings with a MeSH pharmacological action: drugs, biologics, supplements with known activity."""
        ok: set[int] = set()
        for i in range(0, len(ids), 900):
            chunk = ids[i : i + 900]
            ok.update(r[0] for r in self.con.execute(f"SELECT id FROM entities WHERE is_drug=1 AND id IN ({','.join('?' * len(chunk))})", chunk))
        return ok

    def intermediate_ok(self, ids: list[int]) -> set[int]:
        """Headings eligible as intermediates (biological trees, not check-tags or techniques)."""
        ok: set[int] = set()
        for i in range(0, len(ids), 900):
            chunk = ids[i : i + 900]
            ok.update(r[0] for r in self.con.execute(f"SELECT id FROM entities WHERE xok=1 AND id IN ({','.join('?' * len(chunk))})", chunk))
        return ok

    def resolve_refs(self, refs):
        ids = []
        for ref in refs:
            dbn, dbid = ref.split(":", 1)
            ids += [r[0] for r in self.con.execute("SELECT id FROM entities WHERE db=? AND db_id=?", (dbn, dbid))]
        return ids

    def first_link(self, main_con, condition_key, refs, k=FIRST_LINK_K):
        t = self.resolve_refs(refs)
        if not t:
            return None
        pt = ",".join("?" * len(t))
        fl = min_days(main_con, condition_key)
        rows = self.con.execute(f"""SELECT DISTINCT c.pmid, c.d FROM cooc c JOIN paper_cond pc ON pc.paper_id = c.pmid AND pc.condition_key = ?
                                    WHERE (c.s IN ({pt}) OR c.o IN ({pt})) AND c.d >= ? ORDER BY c.d LIMIT ?""", (condition_key, *t, *t, fl, k)).fetchall()
        return _kth_date(rows, k)


# MeSH trees whose headings can act as intermediates: anatomy, organisms below the check-tag level are
# excluded separately, diseases, chemicals and drugs, psychiatry/psychology, biological phenomena.
# Excluded: E (techniques), G17 (mathematical concepts), H (disciplines), I, J, K, L, M (persons), N (health care),
# V (publication characteristics), Z (geographic), and check-tag organisms B01.050.150.900.649 (Humans) etc.
XOK_TREES = ("A", "C", "D", "F", "G")
XNO_PREFIX = ("G17", "B01", "F04")  # mathematical concepts, eukaryote check-tags, behavioral disciplines
CHECK_TAGS = {"Humans", "Animals", "Mice", "Rats", "Male", "Female", "Adult", "Aged", "Aged, 80 and over", "Middle Aged",
              "Young Adult", "Adolescent", "Child", "Child, Preschool", "Infant", "Infant, Newborn", "Pregnancy"}


def _xok(name: str, trees: list[str]) -> int:
    if name in CHECK_TAGS or not trees:
        return 0
    if all(t.startswith(XNO_PREFIX) for t in trees):
        return 0
    return int(any(t[0] in XOK_TREES for t in trees))


def refresh_entities(g: sqlite3.Connection, main_con_path=None) -> int:
    """(Re)build the entities table with the intermediate-eligibility flag xok from MeSH tree numbers."""
    g.execute("DROP TABLE IF EXISTS entities")
    g.execute(f"ATTACH DATABASE '{main_con_path or config.DB_PATH}' AS m")
    g.execute("""CREATE TABLE entities AS
                 SELECT e.id, e.type, e.db, e.db_id, e.name, md.tree_numbers, 0 AS xok,
                        CASE WHEN md.pharm_actions IS NOT NULL THEN 1 ELSE 0 END AS is_drug
                 FROM m.entities e LEFT JOIN m.mesh_descriptors md ON md.ui = e.db_id
                 WHERE e.db='ncbi_mesh' AND e.id IN (SELECT DISTINCT entity_id FROM m.paper_entities WHERE source='mesh')""")
    g.execute("CREATE UNIQUE INDEX ent_id ON entities(id)")
    rows = g.execute("SELECT id, name, tree_numbers FROM entities").fetchall()
    g.executemany("UPDATE entities SET xok=? WHERE id=?", [(_xok(n, json.loads(t) if t else []), i) for i, n, t in rows])
    g.commit()
    g.execute("DETACH DATABASE m")
    return g.execute("SELECT sum(xok) FROM entities").fetchone()[0]


def build_mesh_graph(main_con: sqlite3.Connection, progress=None) -> int:
    """Materialise data/mesh_graph.sqlite from paper_entities(source='mesh') in the main corpus."""
    if MESH_DB.exists():
        MESH_DB.unlink()
    g = sqlite3.connect(MESH_DB)
    g.execute("PRAGMA journal_mode=WAL")
    g.execute("PRAGMA synchronous=OFF")
    refresh_entities(g)
    g.execute(f"ATTACH DATABASE '{config.DB_PATH}' AS m")
    g.execute("""CREATE TABLE doc_dates AS SELECT p.id pmid, CAST(julianday(p.pub_date) - 2440587.5 AS INTEGER) d
                 FROM m.papers p WHERE p.pub_date IS NOT NULL AND p.id IN (SELECT DISTINCT paper_id FROM m.paper_entities WHERE source='mesh')""")
    g.execute("CREATE UNIQUE INDEX dd_pmid ON doc_dates(pmid)")
    g.execute("""CREATE TABLE paper_cond AS SELECT DISTINCT pc.paper_id, pc.condition_key, dd.d
                 FROM m.paper_conditions pc JOIN doc_dates dd ON dd.pmid = pc.paper_id""")
    g.execute("CREATE INDEX pc_cond ON paper_cond(condition_key, d)")
    if progress:
        progress("entities+dates")
    # pairs within a paper, s < o so each pair appears once; only headings marked as entities via MeSH linking
    g.execute("""CREATE TABLE cooc AS
                 SELECT a.entity_id s, b.entity_id o, dd.d d, a.paper_id pmid
                 FROM m.paper_entities a JOIN m.paper_entities b ON b.paper_id = a.paper_id AND b.source='mesh' AND b.entity_id > a.entity_id
                 JOIN doc_dates dd ON dd.pmid = a.paper_id
                 WHERE a.source='mesh'""")
    n = g.execute("SELECT count(*) FROM cooc").fetchone()[0]
    if progress:
        progress(f"cooc rows {n:,}")
    g.execute("CREATE INDEX cooc_sod ON cooc(s, o, d, pmid)")
    g.execute("CREATE INDEX cooc_osd ON cooc(o, s, d, pmid)")
    g.execute("CREATE INDEX cooc_pmid ON cooc(pmid)")
    g.execute("""CREATE TABLE entity_year AS
                 SELECT e, CAST(strftime('%Y', d * 86400, 'unixepoch') AS INTEGER) year, count(*) n FROM (
                   SELECT s e, d FROM cooc UNION ALL SELECT o e, d FROM cooc) GROUP BY e, year""")
    g.execute("CREATE INDEX ey_e ON entity_year(e, year)")
    build_cond_entity_month(g)
    g.execute("CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT)")
    g.execute("INSERT OR REPLACE INTO meta VALUES ('built', ?)", (db.now(),))
    g.commit()
    g.close()
    return n


def build_cond_entity_month(g: sqlite3.Connection) -> int:
    """cond_entity_month(condition_key, e, m, n): papers of each condition mentioning each heading, per month.
    Needs the main db attached as m (as in build_mesh_graph) or an already-built paper_cond table."""
    g.execute("DROP TABLE IF EXISTS cond_entity_month")
    g.execute("""CREATE TABLE cond_entity_month AS
                 SELECT pc.condition_key, e, (CAST(strftime('%Y', pc.d * 86400, 'unixepoch') AS INTEGER) * 12
                        + CAST(strftime('%m', pc.d * 86400, 'unixepoch') AS INTEGER) - 1) m, count(DISTINCT pmid) n
                 FROM (SELECT s e, pmid FROM cooc UNION ALL SELECT o e, pmid FROM cooc) x
                 JOIN paper_cond pc ON pc.paper_id = x.pmid
                 GROUP BY pc.condition_key, e, m""")
    g.execute("CREATE INDEX cem_cond ON cond_entity_month(condition_key, m)")
    g.commit()
    return g.execute("SELECT count(*) FROM cond_entity_month").fetchone()[0]
