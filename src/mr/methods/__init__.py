"""Candidate-generation methods. Each returns [(entity_ref, score), ...] sorted best first,
where entity_ref is 'db:db_id' (e.g. 'ncbi_mesh:D005337', 'ncbi_gene:10810').

Signature: method(con, a_papers: set[int], cutoff: str, kind: str, condition_key: str, **kw)
a_papers: local paper ids forming condition A's literature before cutoff (local-corpus methods).
condition_key: registry key, from which global-graph methods resolve A's MeSH id.
"""

from collections.abc import Callable

REGISTRY: dict[str, Callable] = {}


def register(name: str):
    def deco(fn):
        REGISTRY[name] = fn
        return fn
    return deco


def refs_for(con, ranked: list[tuple[int, float]]) -> list[tuple[str, float]]:
    """Map local entity ids to refs, keeping order and dropping duplicates (same concept from two sources)."""
    ids = [e for e, _ in ranked]
    lookup: dict[int, str] = {}
    for i in range(0, len(ids), 900):
        chunk = ids[i : i + 900]
        for r in con.execute(f"SELECT id, db || ':' || db_id FROM entities WHERE id IN ({','.join('?' * len(chunk))})", chunk):
            lookup[r[0]] = r[1]
    seen: set[str] = set()
    out = []
    for e, sc in ranked:
        ref = lookup.get(e)
        if ref and ref not in seen:
            seen.add(ref)
            out.append((ref, sc))
    return out


from mr.methods import baselines, graph_methods, treatment_transfer  # noqa: E402,F401
