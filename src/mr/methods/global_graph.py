"""Methods over the PubMed-wide PubTator3 relation graph (data/global.sqlite), time-sliced by pmid_dates.

A is resolved from the condition registry's MeSH id. Entities are typed (disease, chemical, gene, ...)
and refs follow the local convention: ncbi_mesh:<id> for disease/chemical, ncbi_gene:<id>, ncbi_taxonomy:<id>.
"""

import math

from mr.methods import register
from mr.sources import pubtator_bulk as pb

_REF_DB = {"disease": "ncbi_mesh", "chemical": "ncbi_mesh", "gene": "ncbi_gene", "species": "ncbi_taxonomy"}
KIND_TYPES = {"treatment": ("chemical",), "mechanism": ("disease", "chemical", "gene")}
GENERIC_LIMIT = 0.005  # drop intermediates with relations in more than this fraction of dated PMIDs (hubs: 'Neoplasms', 'Inflammation')


def ref(type_: str, db_id: str) -> str:
    return f"{_REF_DB.get(type_, 'pubtator')}:{db_id}"


def a_entities(g, con, condition_key: str) -> list[int]:
    row = con.execute("SELECT mesh_id FROM conditions WHERE key=?", (condition_key,)).fetchone()
    if not row or not row[0]:
        return []
    return [r[0] for r in g.execute("SELECT id FROM gentities WHERE type='disease' AND db_id=?", (row[0],))]


def _neighbours(g, ids: list[int], cutoff: str) -> dict[int, int]:
    """entity -> number of distinct PMIDs before cutoff in which it is related (either direction) to any of ids."""
    if not ids:
        return {}
    ph = ",".join("?" * len(ids))
    dc = pb.days(cutoff)
    q = f"""SELECT e, count(DISTINCT pmid) FROM (
              SELECT o e, pmid FROM grel_dated WHERE s IN ({ph}) AND d < ?
              UNION ALL
              SELECT s e, pmid FROM grel_dated WHERE o IN ({ph}) AND d < ?)
            GROUP BY e"""
    return {r[0]: r[1] for r in g.execute(q, (*ids, dc, *ids, dc))}


def _types(g, ids: list[int]) -> dict[int, tuple[str, str]]:
    out = {}
    for i in range(0, len(ids), 900):
        chunk = ids[i : i + 900]
        for r in g.execute(f"SELECT id, type, db_id FROM gentities WHERE id IN ({','.join('?' * len(chunk))})", chunk):
            out[r[0]] = (r[1], r[2])
    return out


def _intermediates(g, con, cutoff, condition_key, max_intermediates, min_ax):
    a_ids = a_entities(g, con, condition_key)
    if not a_ids:
        return a_ids, {}, [], {}
    known = _neighbours(g, a_ids, cutoff)
    year = int(cutoff[:4])
    total_pmids = g.execute("SELECT count(*) FROM pmid_dates WHERE pub_date < ?", (cutoff,)).fetchone()[0] or 1
    xs = sorted(((e, n) for e, n in known.items() if n >= min_ax), key=lambda x: -x[1])
    x_ids, deg = [], {}
    for e, n in xs:
        d = g.execute("SELECT coalesce(sum(n), 0) FROM entity_year WHERE e=? AND year < ?", (e, year)).fetchone()[0]
        if total_pmids >= 10_000 and d / total_pmids > GENERIC_LIMIT:
            continue
        x_ids.append(e)
        deg[e] = d
        if len(x_ids) >= max_intermediates:
            break
    return a_ids, known, x_ids, deg


def _paths(g, x_ids: list[int], cutoff: str) -> dict[int, dict[int, int]]:
    """c -> {x: n_pmids}: one small indexed GROUP BY per intermediate instead of one giant temp b-tree."""
    dc = pb.days(cutoff)
    out: dict[int, dict[int, int]] = {}
    for x in x_ids:
        for c, n in g.execute("SELECT o, count(DISTINCT pmid) FROM grel_dated WHERE s=? AND d<? GROUP BY o", (x, dc)):
            out.setdefault(c, {})[x] = out.get(c, {}).get(x, 0) + n
        for c, n in g.execute("SELECT s, count(DISTINCT pmid) FROM grel_dated WHERE o=? AND d<? GROUP BY s", (x, dc)):
            out.setdefault(c, {})[x] = out.get(c, {}).get(x, 0) + n
    return out


def _rank(g, paths, known, a_ids, kind, score_fn) -> list[tuple[str, float]]:
    types = _types(g, list(paths))
    want = KIND_TYPES.get(kind, KIND_TYPES["mechanism"])
    out = []
    for c, xs in paths.items():
        if c in known or c in a_ids:
            continue
        t = types.get(c)
        if not t or t[0] not in want:
            continue
        out.append((ref(*t), score_fn(c, xs)))
    out.sort(key=lambda x: -x[1])
    return out


@register("abc_global")
def abc_global(con, a_papers, cutoff, kind, condition_key=None, max_intermediates: int = 200, min_ax: int = 2, **kw):
    """Swanson open discovery on the PubMed-wide graph: candidates C not linked to A before cutoff, scored by the
    number of distinct intermediates X (linked to A) that are linked to C, times log of supporting papers."""
    g = pb.connect()
    a_ids, known, x_ids, deg = _intermediates(g, con, cutoff, condition_key, max_intermediates, min_ax)
    if not x_ids:
        return []
    paths = _paths(g, x_ids, cutoff)
    return _rank(g, paths, known, a_ids, kind, lambda c, xs: len(xs) * math.log1p(sum(xs.values())))


@register("dwpc_global")
def dwpc_global(con, a_papers, cutoff, kind, condition_key=None, max_intermediates: int = 300, min_ax: int = 2, damping: float = 0.4, **kw):
    """Degree-weighted path count (Rephetio-style): each A-X-C path is weighted by (deg_X * deg_C)^-damping so that
    hub intermediates ('Inflammation') and hub candidates contribute less than specific ones."""
    g = pb.connect()
    a_ids, known, x_ids, deg = _intermediates(g, con, cutoff, condition_key, max_intermediates, min_ax)
    if not x_ids:
        return []
    paths = _paths(g, x_ids, cutoff)
    year = int(cutoff[:4])
    cdeg: dict[int, int] = {}
    for i in range(0, len(paths), 900):
        chunk = list(paths)[i : i + 900]
        for e, n in g.execute(f"SELECT e, sum(n) FROM entity_year WHERE year < ? AND e IN ({','.join('?' * len(chunk))}) GROUP BY e", (year, *chunk)):
            cdeg[e] = n

    def score(c, xs):
        dc_ = max(cdeg.get(c, 1), 1) ** damping
        return sum(math.log1p(n) / (max(deg.get(x, 1), 1) ** damping) for x, n in xs.items()) / dc_

    return _rank(g, paths, known, a_ids, kind, score)


@register("popularity_global")
def popularity_global(con, a_papers, cutoff, kind, condition_key=None, **kw):
    g = pb.connect()
    a_ids = a_entities(g, con, condition_key)
    known = _neighbours(g, a_ids, cutoff) if a_ids else {}
    want = KIND_TYPES.get(kind, KIND_TYPES["mechanism"])
    # year granularity: counts strictly before the cutoff year (a few months coarser than the cutoff date)
    rows = g.execute("SELECT e, sum(n) n FROM entity_year WHERE year < ? GROUP BY e HAVING n >= 3", (int(cutoff[:4]),)).fetchall()
    types = _types(g, [r[0] for r in rows])
    out = [(ref(*types[e]), float(n)) for e, n in rows if e in types and types[e][0] in want and e not in known]
    out.sort(key=lambda x: -x[1])
    return out
