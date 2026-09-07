"""Candidate-generation methods. Each returns [(entity_id, score), ...] sorted best first.

Signature: method(con, a_papers: set[int], cutoff: str, candidate_type: str, **kw) -> list[tuple[int, float]]
where a_papers is the set of paper ids forming condition A's literature before cutoff.
"""

from collections.abc import Callable

REGISTRY: dict[str, Callable] = {}


def register(name: str):
    def deco(fn):
        REGISTRY[name] = fn
        return fn
    return deco


from mr.methods import baselines  # noqa: E402,F401
