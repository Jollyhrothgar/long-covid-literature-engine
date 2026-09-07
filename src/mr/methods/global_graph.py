"""Methods over the PubMed-wide PubTator3 relation graph (data/global.sqlite), time-sliced by pmid_dates.

A is resolved from the condition registry's MeSH id. Entities are typed (disease, chemical, gene, ...)
and refs follow the local convention: ncbi_mesh:<id> for disease/chemical, ncbi_gene:<id>, ncbi_taxonomy:<id>.
"""

import math

from mr.methods import register
from mr.sources import pubtator_bulk as pb

_REF_DB = {"disease": "ncbi_mesh", "chemical": "ncbi_mesh", "gene": "ncbi_gene", "species": "ncbi_taxonomy"}
KIND_TYPES = {"treatment": ("chemical",), "mechanism": ("disease", "chemical", "gene")}
GENERIC_LIMIT = 0.02  # drop intermediates linked to more than this fraction of all dated PMIDs (e.g. 'Humans', 'Neoplasms')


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
    q = f"""SELECT e, count(DISTINCT pmid) FROM (
              SELECT r.o e, r.pmid FROM grelations r JOIN pmid_dates d ON d.pmid=r.pmid WHERE r.s IN ({ph}) AND d.pub_date < ?
              UNION ALL
              SELECT r.s e, r.pmid FROM grelations r JOIN pmid_dates d ON d.pmid=r.pmid WHERE r.o IN ({ph}) AND d.pub_date < ?)
            GROUP BY e"""
    return {r[0]: r[1] for r in g.execute(q, (*ids, cutoff, *ids, cutoff))}


def _types(g, ids: list[int]) -> dict[int, tuple[str, str]]:
    out = {}
    for i in range(0, len(ids), 900):
        chunk = ids[i : i + 900]
        for r in g.execute(f"SELECT id, type, db_id FROM gentities WHERE id IN ({','.join('?' * len(chunk))})", chunk):
            out[r[0]] = (r[1], r[2])
    return out


@register("abc_global")
def abc_global(con, a_papers, cutoff, kind, condition_key=None, max_intermediates: int = 200, min_ax: int = 2, **kw):
    g = pb.connect()
    a_ids = a_entities(g, con, condition_key)
    if not a_ids:
        return []
    known = _neighbours(g, a_ids, cutoff)
    total_pmids = g.execute("SELECT count(*) FROM pmid_dates WHERE pub_date < ?", (cutoff,)).fetchone()[0] or 1
    deg = {}
    xs = [(e, n) for e, n in known.items() if n >= min_ax]
    xs.sort(key=lambda x: -x[1])
    x_ids = []
    for e, n in xs:
        if total_pmids >= 10_000:  # generic filter is meaningless on tiny graphs
            d = g.execute("SELECT (SELECT count(*) FROM grelations WHERE s=?) + (SELECT count(*) FROM grelations WHERE o=?)", (e, e)).fetchone()[0]
            deg[e] = d
            if d / total_pmids > GENERIC_LIMIT:
                continue
        x_ids.append(e)
        if len(x_ids) >= max_intermediates:
            break
    if not x_ids:
        return []
    ph = ",".join("?" * len(x_ids))
    q = f"""SELECT c, count(DISTINCT x) n_x, count(DISTINCT pmid) n_p FROM (
              SELECT r.s x, r.o c, r.pmid FROM grelations r JOIN pmid_dates d ON d.pmid=r.pmid WHERE r.s IN ({ph}) AND d.pub_date < ?
              UNION ALL
              SELECT r.o x, r.s c, r.pmid FROM grelations r JOIN pmid_dates d ON d.pmid=r.pmid WHERE r.o IN ({ph}) AND d.pub_date < ?)
            GROUP BY c"""
    rows = g.execute(q, (*x_ids, cutoff, *x_ids, cutoff)).fetchall()
    types = _types(g, [r[0] for r in rows])
    want = KIND_TYPES.get(kind, KIND_TYPES["mechanism"])
    out = []
    for c, n_x, n_p in rows:
        if c in known or c in a_ids:
            continue
        t = types.get(c)
        if not t or t[0] not in want:
            continue
        out.append((ref(*t), n_x * math.log1p(n_p)))
    out.sort(key=lambda x: -x[1])
    return out


@register("popularity_global")
def popularity_global(con, a_papers, cutoff, kind, condition_key=None, **kw):
    g = pb.connect()
    a_ids = a_entities(g, con, condition_key)
    known = _neighbours(g, a_ids, cutoff) if a_ids else {}
    want = KIND_TYPES.get(kind, KIND_TYPES["mechanism"])
    q = f"""SELECT e, count(*) n FROM (
              SELECT r.s e FROM grelations r JOIN pmid_dates d ON d.pmid=r.pmid WHERE d.pub_date < ?
              UNION ALL SELECT r.o e FROM grelations r JOIN pmid_dates d ON d.pmid=r.pmid WHERE d.pub_date < ?)
            GROUP BY e HAVING n >= 3"""
    rows = g.execute(q, (cutoff, cutoff)).fetchall()
    types = _types(g, [r[0] for r in rows])
    out = [(ref(*types[e]), float(n)) for e, n in rows if e in types and types[e][0] in want and e not in known]
    out.sort(key=lambda x: -x[1])
    return out
