"""Retrieval evaluation for the passage index: does each gold question surface its expected papers?"""

import json

from mr import index


def load(path: str) -> list[dict]:
    with open(path) as f:
        return json.load(f)["questions"]


def run(con, gold_path: str, k: int = 20, dense: bool = True, kinds=None) -> list[dict]:
    out = []
    emb = index.Embedder() if dense else None
    for q in load(gold_path):
        hits = index.search(con, q["q"], k=k, kinds=kinds, dense=dense, embedder=emb, per_paper=1)
        ranked = [h.meta.get("pmid") or h.meta.get("epmc_id") for h in hits]
        expect = set(map(str, q["pmids"]))
        first = next((i for i, p in enumerate(ranked, 1) if p in expect), None)
        out.append({"tag": q.get("tag", q["q"][:40]), "expected": len(expect), "found": len(expect & set(ranked)),
                    "first_rank": first, "k": k})
    return out


def summarize(res: list[dict]) -> dict:
    n = len(res) or 1
    return {"questions": len(res), "any_hit": sum(1 for r in res if r["first_rank"]) / n,
            "recall": sum(r["found"] / r["expected"] for r in res) / n,
            "mrr": sum(1 / r["first_rank"] for r in res if r["first_rank"]) / n}


def to_markdown(res: list[dict]) -> str:
    s = summarize(res)
    lines = [f"questions {s['questions']}  any-hit@k {s['any_hit']:.2f}  recall@k {s['recall']:.2f}  MRR {s['mrr']:.3f}", "",
             "| question | expected | found | first rank |", "|---|---|---|---|"]
    for r in res:
        lines.append(f"| {r['tag']} | {r['expected']} | {r['found']} | {r['first_rank'] or '-'} |")
    return "\n".join(lines)
