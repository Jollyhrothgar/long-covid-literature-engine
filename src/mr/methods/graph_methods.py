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
GENERIC_LIMIT = {"global": 0.005, "mesh": 1.0}


def _setup(g: G.Graph, con, cutoff, condition_key, max_intermediates, min_ax):
    floor = G.min_days(con, condition_key)
    if isinstance(g, G.MeshGraph):
        a_ids: list[int] = []
        known = g.neighbours_of_condition(condition_key, cutoff, floor)
    else:
        a_ids = g.a_ids(con, condition_key)
        known = g.neighbours(a_ids, cutoff, floor) if a_ids else {}
    year = int(cutoff[:4])
    total = g.total_docs(cutoff)
    xs = sorted(((e, n) for e, n in known.items() if n >= min_ax), key=lambda x: -x[1])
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
    out = []
    for c, agg in paths.items():
        if c in known or c in a_ids:
            continue
        t = types.get(c)
        if not t or t[0] not in want:
            continue
        out.append((g.ref_of(t), score_fn(c, agg)))
    out.sort(key=lambda x: -x[1])
    return out


def make_methods(backend: str, factory):
    @register(f"abc_{backend}")
    def abc(con, a_papers, cutoff, kind, condition_key=None, max_intermediates=200, min_ax=2, **kw):
        g = factory()
        a_ids, known, x_ids, deg = _setup(g, con, cutoff, condition_key, max_intermediates, min_ax)
        if not x_ids:
            return []
        paths = g.paths(x_ids, cutoff)
        return _rank(g, paths, known, a_ids, kind, lambda c, agg: agg[0] * math.log1p(agg[1]))

    @register(f"dwpc_{backend}")
    def dwpc(con, a_papers, cutoff, kind, condition_key=None, max_intermediates=300, min_ax=2, damping=0.4, **kw):
        g = factory()
        a_ids, known, x_ids, deg = _setup(g, con, cutoff, condition_key, max_intermediates, min_ax)
        if not x_ids:
            return []
        xw = {x: 1.0 / (max(deg.get(x, 1), 1) ** damping) for x in x_ids}
        paths = g.paths(x_ids, cutoff, xw)
        cdeg = g.degrees(list(paths), int(cutoff[:4]))

        def score(c, agg):
            return agg[2] / (max(cdeg.get(c, 1), 1) ** damping)

        return _rank(g, paths, known, a_ids, kind, score)

    @register(f"popularity_{backend}")
    def popularity(con, a_papers, cutoff, kind, condition_key=None, **kw):
        g = factory()
        a_ids, known, _, _ = _setup(g, con, cutoff, condition_key, 0, 1)
        rows = g.popularity(int(cutoff[:4]))
        types = g.types([e for e, _ in rows])
        want = KIND_TYPES[kind if kind in KIND_TYPES else "mechanism"][g.name]
        out = [(g.ref_of(types[e]), float(n)) for e, n in rows if e in types and types[e][0] in want and e not in known and e not in a_ids]
        out.sort(key=lambda x: -x[1])
        return out


make_methods("global", G.GlobalGraph)
make_methods("mesh", G.MeshGraph)
