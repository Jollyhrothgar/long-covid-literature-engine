"""Baselines every real method must beat: random, popularity, and Swanson ABC path count."""

import random

from mr.methods import refs_for, register

MECHANISM_TYPES = ("disease", "gene", "chemical", "phenomenon", "anatomy", "go", "mesh", "other")
TREATMENT_TYPES = ("chemical",)


def types_for(kind: str) -> tuple[str, ...]:
    return TREATMENT_TYPES if kind == "treatment" else MECHANISM_TYPES


def _tmp_a(con, a_papers: set[int]) -> None:
    con.execute("DROP TABLE IF EXISTS temp.a_papers")
    con.execute("CREATE TEMP TABLE a_papers (paper_id INTEGER PRIMARY KEY)")
    con.executemany("INSERT OR IGNORE INTO temp.a_papers VALUES (?)", [(p,) for p in a_papers])


def linked_to_a(con, a_papers: set[int]) -> dict[int, int]:
    """entity_id -> number of A papers (before cutoff) mentioning it."""
    _tmp_a(con, a_papers)
    return {r[0]: r[1] for r in con.execute(
        "SELECT pe.entity_id, count(DISTINCT pe.paper_id) FROM paper_entities pe JOIN temp.a_papers a ON a.paper_id=pe.paper_id GROUP BY pe.entity_id")}


def candidate_pool(con, cutoff: str, types: tuple[str, ...], min_papers: int = 3) -> dict[int, int]:
    """entity_id -> total papers before cutoff, for entities of the given types with at least min_papers."""
    q = f"""SELECT pe.entity_id, count(DISTINCT pe.paper_id) n FROM paper_entities pe
            JOIN papers p ON p.id=pe.paper_id JOIN entities e ON e.id=pe.entity_id
            WHERE p.pub_date < ? AND e.type IN ({','.join('?' * len(types))})
            GROUP BY pe.entity_id HAVING n >= ?"""
    return {r[0]: r[1] for r in con.execute(q, (cutoff, *types, min_papers))}


@register("random")
def random_baseline(con, a_papers, cutoff, kind, seed: int = 0, **kw):
    pool = candidate_pool(con, cutoff, types_for(kind))
    known = linked_to_a(con, a_papers)
    cands = [e for e in pool if e not in known]
    rng = random.Random(seed)
    rng.shuffle(cands)
    return refs_for(con, [(e, 1.0) for e in cands])


@register("popularity")
def popularity(con, a_papers, cutoff, kind, **kw):
    pool = candidate_pool(con, cutoff, types_for(kind))
    known = linked_to_a(con, a_papers)
    return refs_for(con, sorted(((e, float(n)) for e, n in pool.items() if e not in known), key=lambda x: -x[1]))


@register("abc")
def abc(con, a_papers, cutoff, kind, max_intermediates: int = 300, min_ax: int = 2, **kw):
    """Swanson open discovery: rank C not linked to A by the number of distinct intermediates X
    (X linked to A) that co-occur with C in non-A papers before cutoff, weighted by log co-occurrence."""
    known = linked_to_a(con, a_papers)  # also creates temp.a_papers
    # intermediates: entities most tied to A, excluding the most generic (species, methods)
    xs = sorted(((e, n) for e, n in known.items() if n >= min_ax), key=lambda x: -x[1])
    x_ids = [e for e, _ in xs[:max_intermediates]]
    if not x_ids:
        return []
    con.execute("DROP TABLE IF EXISTS temp.xs")
    con.execute("CREATE TEMP TABLE xs (entity_id INTEGER PRIMARY KEY)")
    con.executemany("INSERT OR IGNORE INTO temp.xs VALUES (?)", [(e,) for e in x_ids])
    types = types_for(kind)
    q = f"""
      SELECT c.entity_id, count(DISTINCT x.entity_id) n_x, count(DISTINCT c.paper_id) n_p
      FROM paper_entities x
      JOIN temp.xs ON temp.xs.entity_id = x.entity_id
      JOIN paper_entities c ON c.paper_id = x.paper_id AND c.entity_id != x.entity_id
      JOIN papers p ON p.id = c.paper_id
      JOIN entities e ON e.id = c.entity_id
      WHERE p.pub_date < ? AND e.type IN ({','.join('?' * len(types))})
        AND c.paper_id NOT IN (SELECT paper_id FROM temp.a_papers)
      GROUP BY c.entity_id"""
    import math
    out = []
    for cid, n_x, n_p in con.execute(q, (cutoff, *types)):
        if cid in known:
            continue
        out.append((cid, n_x * math.log1p(n_p)))
    out.sort(key=lambda x: -x[1])
    return refs_for(con, out)
