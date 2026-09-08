"""ABC, degree-weighted path count and popularity over any Graph backend (mr.graph)."""

import math

from mr import graph as G
from mr.methods import register

KIND_TYPES = {
    "treatment": {"global": ("chemical",), "mesh": ("chemical",)},
    "mechanism": {"global": ("disease", "chemical", "gene"), "mesh": ("disease", "chemical", "gene", "phenomenon", "anatomy", "mesh")},
}
# hub intermediates: exclude on the relation graph (they are cheap to skip and add noise); keep on the MeSH graph,
# where 'COVID-19' is the bridge from PASC papers to the acute literature, and let dwpc down-weight them instead.
GENERIC_LIMIT = {"global": 0.005, "mesh": 0.05}

# Predicate-aware last hop on the relation graph: only causal / therapeutic edges between the
# intermediate and the candidate, not bare co-mention 'associate'.
SEMANTIC_PREDS = ("treat", "cause", "prevent", "inhibit", "stimulate", "negative_correlate", "positive_correlate")

# Sister-condition transfer: intermediates are drawn from these literatures as well as A's own, so that
# a condition born in 2020 can borrow decades of ME/CFS, POTS and fibromyalgia evidence. 'known' stays A-only.
SISTERS = {
    "pasc": ["mecfs", "pots", "dysautonomia", "mcas", "fibromyalgia", "postviral_general", "sfn", "covid19_acute", "misc"],
    "mecfs": ["pasc", "pots", "fibromyalgia", "gulf_war", "qfever_fatigue", "post_lyme", "postviral_general"],
    "multiple_sclerosis": ["ebv_ms", "gbs_postinfectious", "sjogren_viral"],
}


def _setup(g: G.Graph, con, cutoff, condition_key, max_intermediates, min_ax, transfer: bool = False):
    floor = G.min_days(con, condition_key)
    sisters = SISTERS.get(condition_key, []) if transfer else []
    if isinstance(g, G.MeshGraph):
        a_ids: list[int] = []
        known = g.neighbours_of_condition(condition_key, cutoff, floor)
        pool = g.neighbours_of_condition([condition_key, *sisters], cutoff) if sisters else known
    else:
        a_ids = g.a_ids(con, condition_key)
        known = g.neighbours(a_ids, cutoff, floor) if a_ids else {}
        s_ids = g.a_ids(con, sisters) if sisters else []
        pool = dict(known)
        if s_ids:
            for e, n in g.neighbours(s_ids, cutoff).items():
                pool[e] = pool.get(e, 0) + n
    year = int(cutoff[:4])
    total = g.total_docs(cutoff)
    eligible = g.intermediate_ok([e for e, n in pool.items() if n >= min_ax])
    xs = sorted(((e, n) for e, n in pool.items() if n >= min_ax and e in eligible), key=lambda x: -x[1])
    x_ids, deg = [], {}
    for e, n in xs:
        d = g.degree(e, year)
        if total >= 10_000 and d / total > GENERIC_LIMIT[g.name]:
            continue
        x_ids.append(e)
        deg[e] = d
        if len(x_ids) >= max_intermediates:
            break
    return a_ids, known, x_ids, deg


def _rank(g: G.Graph, paths, known, a_ids, kind, score_fn):
    types = g.types(list(paths))
    want = KIND_TYPES[kind if kind in KIND_TYPES else "mechanism"][g.name]
    drugs = g.drugs(list(paths)) if kind == "treatment" else None
    out = []
    for c, agg in paths.items():
        if c in known or c in a_ids:
            continue
        t = types.get(c)
        if not t or t[0] not in want:
            continue
        if drugs is not None and c not in drugs:
            continue
        out.append((g.ref_of(t), score_fn(c, agg)))
    out.sort(key=lambda x: -x[1])
    return out


def make_methods(backend: str, factory, transfer: bool = False, semantic: bool = False):
    suffix = f"{'sem_' if semantic else ''}{'transfer_' if transfer else ''}{backend}"

    def _preds(g):
        return g.pred_ids(SEMANTIC_PREDS) if semantic else ()

    @register(f"abc_{suffix}")
    def abc(con, a_papers, cutoff, kind, condition_key=None, max_intermediates=200, min_ax=2, **kw):
        g = factory()
        a_ids, known, x_ids, deg = _setup(g, con, cutoff, condition_key, max_intermediates, min_ax, transfer)
        if not x_ids:
            return []
        paths = g.paths(x_ids, cutoff, preds=_preds(g))
        return _rank(g, paths, known, a_ids, kind, lambda c, agg: agg[0] * math.log1p(agg[1]))

    @register(f"dwpc_{suffix}")
    def dwpc(con, a_papers, cutoff, kind, condition_key=None, max_intermediates=300, min_ax=2, damping=0.4, **kw):
        g = factory()
        a_ids, known, x_ids, deg = _setup(g, con, cutoff, condition_key, max_intermediates, min_ax, transfer)
        if not x_ids:
            return []
        xw = {x: 1.0 / (max(deg.get(x, 1), 1) ** damping) for x in x_ids}
        paths = g.paths(x_ids, cutoff, xw, preds=_preds(g))
        cdeg = g.degrees(list(paths), int(cutoff[:4]))

        def score(c, agg):
            return agg[2] / (max(cdeg.get(c, 1), 1) ** damping)

        return _rank(g, paths, known, a_ids, kind, score)

    if semantic:
        return  # popularity has no last hop; only path methods get a semantic variant

    @register(f"popularity_{suffix}")
    def popularity(con, a_papers, cutoff, kind, condition_key=None, **kw):
        """Plain: entities by total activity before cutoff. Transfer: entities by activity within the sister
        literatures (what is prominent in ME/CFS, POTS, ... but not yet linked to A)."""
        g = factory()
        if transfer:
            sisters = SISTERS.get(condition_key, [])
            floor = G.min_days(con, condition_key)
            if isinstance(g, G.MeshGraph):
                known = g.neighbours_of_condition(condition_key, cutoff, floor)
                pool = g.neighbours_of_condition(sisters, cutoff) if sisters else {}
            else:
                a_ids = g.a_ids(con, condition_key)
                known = g.neighbours(a_ids, cutoff, floor) if a_ids else {}
                s_ids = g.a_ids(con, sisters)
                pool = g.neighbours(s_ids, cutoff) if s_ids else {}
            rows = list(pool.items())
            a_ids = a_ids if not isinstance(g, G.MeshGraph) else []
        else:
            a_ids, known, _, _ = _setup(g, con, cutoff, condition_key, 0, 1)
            rows = g.popularity(int(cutoff[:4]))
        types = g.types([e for e, _ in rows])
        want = KIND_TYPES[kind if kind in KIND_TYPES else "mechanism"][g.name]
        drugs = g.drugs([e for e, _ in rows]) if kind == "treatment" else None
        out = [(g.ref_of(types[e]), float(n)) for e, n in rows
               if e in types and types[e][0] in want and e not in known and e not in a_ids and (drugs is None or e in drugs)]
        out.sort(key=lambda x: -x[1])
        return out


make_methods("global", G.GlobalGraph)
make_methods("mesh", G.MeshGraph)
make_methods("global", G.GlobalGraph, transfer=True)
make_methods("mesh", G.MeshGraph, transfer=True)
make_methods("global", G.GlobalGraph, transfer=True, semantic=True)
