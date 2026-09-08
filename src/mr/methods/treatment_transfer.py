"""Mechanism-matched treatment transfer on the PubMed-wide relation graph.

Candidates: chemicals with 'treat' edges to a sister condition before the cutoff and no edge of any
kind to A. Score combines (a) how much therapeutic evidence exists in the sister literatures and
(b) how many of A's own mechanism entities (genes, chemicals, diseases linked to A) the candidate
has causal/therapeutic edges with. (b) is what separates "a drug used in ME/CFS" from "a drug used
in ME/CFS that acts on something PASC papers implicate".
"""

import math

from mr import graph as G
from mr.methods import register
from mr.methods.graph_methods import SEMANTIC_PREDS, SISTERS


@register("treat_transfer_global")
def treat_transfer_global(con, a_papers, cutoff, kind, condition_key=None, max_mech: int = 300, min_ax: int = 2,
                          mech_weight: float = 1.0, damping: float = 0.4, **kw):
    g = G.GlobalGraph()
    a_ids = g.a_ids(con, condition_key)
    if not a_ids:
        return []
    floor = G.min_days(con, condition_key)
    known = g.neighbours(a_ids, cutoff, floor)
    sisters = SISTERS.get(condition_key, [])
    s_ids = g.a_ids(con, sisters)
    if not s_ids:
        return []
    dc = G.days(cutoff)
    treat = g.pred_ids(("treat",))
    ph = ",".join("?" * len(s_ids))
    # (a) therapeutic evidence in sister literatures: chemical -> distinct docs with a treat edge to any sister
    evid = {r[0]: r[1] for r in g.con.execute(
        f"SELECT s, count(DISTINCT pmid) FROM grel_dated WHERE o IN ({ph}) AND pred IN ({','.join('?' * len(treat))}) AND d < ? GROUP BY s",
        (*s_ids, *treat, dc))}
    types = g.types(list(evid))
    cands = [c for c in evid if types.get(c, ("",))[0] == "chemical" and c not in known and c not in a_ids]
    if not cands:
        return []
    # (b) mechanism overlap: A's linked entities (excluding hubs) that the candidate has semantic edges with
    year = int(cutoff[:4])
    total = g.total_docs(cutoff)
    mech = sorted(((e, n) for e, n in known.items() if n >= min_ax), key=lambda x: -x[1])
    x_ids, deg = [], {}
    for e, n in mech:
        d = g.degree(e, year)
        if total >= 10_000 and d / total > 0.005:
            continue
        x_ids.append(e)
        deg[e] = d
        if len(x_ids) >= max_mech:
            break
    xw = {x: 1.0 / (max(deg[x], 1) ** damping) for x in x_ids}
    sem = g.pred_ids(SEMANTIC_PREDS)
    overlap: dict[int, float] = {}
    if x_ids:
        agg = g.paths(x_ids, cutoff, xw, preds=sem)
        for c, (nx, sn, ws) in agg.items():
            overlap[c] = ws
    cdeg = g.degrees(cands, year)
    out = []
    for c in cands:
        a = math.log1p(evid[c])
        b = overlap.get(c, 0.0)
        score = a * (1.0 + mech_weight * b) / (max(cdeg.get(c, 1), 1) ** (damping / 2))
        out.append((g.ref_of(types[c]), score))
    out.sort(key=lambda x: -x[1])
    return out
