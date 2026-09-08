"""Lead-time backtesting of candidate-generation methods against the gold set (docs/validation.md)."""

import json
import time
from datetime import date, timedelta
from pathlib import Path

from mr import db
from mr.methods import REGISTRY

DEFAULT_OFFSETS = (0, 6, 12, 24, 36)  # months before disclosure
KS = (10, 50, 200)


def load_gold(path: Path) -> list[dict]:
    return json.loads(Path(path).read_text())["entries"]


def cutoff_date(disclosure: str, months: int) -> str:
    d = date.fromisoformat(disclosure)
    m = d.month - months
    y = d.year + (m - 1) // 12
    m = (m - 1) % 12 + 1
    return date(y, m, min(d.day, 28)).isoformat()


def resolve_targets(con, refs: list[str]) -> set[str]:
    """Targets are entity refs 'db:db_id'; all are valid targets whether or not the local db has seen them."""
    return set(refs)


def targets_seen(con, refs: set[str]) -> int:
    n = 0
    for ref in refs:
        dbn, dbid = ref.split(":", 1)
        if con.execute("SELECT 1 FROM entities WHERE db=? AND db_id=? LIMIT 1", (dbn, dbid)).fetchone():
            n += 1
    return n


def representable(con, method: str, refs: set[str]) -> bool:
    """Can this method's vocabulary express any target at all? Global methods use the PubTator relation
    graph (gene/disease/chemical ids); local methods use the corpus entity table (MeSH headings included)."""
    if method.endswith("_global"):
        from mr.sources import pubtator_bulk as pb
        g = pb.connect()
        for ref in refs:
            dbn, dbid = ref.split(":", 1)
            if g.execute("SELECT 1 FROM gentities WHERE db_id=? LIMIT 1", (dbid,)).fetchone():
                return True
        return False
    if method.endswith("_mesh"):
        from mr import graph as G
        g = G.MeshGraph()
        for ref in refs:
            dbn, dbid = ref.split(":", 1)
            if g.con.execute("SELECT 1 FROM entities WHERE db=? AND db_id=? LIMIT 1", (dbn, dbid)).fetchone():
                return True
        return False
    return targets_seen(con, refs) > 0


def a_papers(con, condition_key: str, cutoff: str) -> set[int]:
    return {r[0] for r in con.execute(
        "SELECT DISTINCT p.id FROM papers p JOIN paper_conditions pc ON pc.paper_id=p.id WHERE pc.condition_key=? AND p.pub_date < ?",
        (condition_key, cutoff))}


def rank_of(ranked: list[tuple[str, float]], targets: set[str]) -> int | None:
    for i, (e, _) in enumerate(ranked, 1):
        if e in targets:
            return i
    return None


def graph_for(method: str):
    from mr import graph as G
    if method.endswith("_global"):
        return G.GlobalGraph()
    if method.endswith("_mesh"):
        return G.MeshGraph()
    return None


def known_at(graph, con, condition_key: str, cutoff: str, targets: set[str]) -> bool:
    """Is any target already linked to A in this graph before the cutoff?"""
    if graph is None:
        return False
    # strict: any linking doc at or before the cutoff makes the target known (the methods exclude such entities)
    fl = graph.first_link(con, condition_key, targets, k=1)
    return bool(fl and fl < cutoff)


def run(con, gold: list[dict], methods: list[str], offsets=DEFAULT_OFFSETS, only_tags: list[str] | None = None,
        anchor: str = "first-link") -> dict:
    """anchor='disclosure': cutoffs relative to the landmark paper's date.
    anchor='first-link': cutoffs relative to the earliest doc linking A to the target in the method's own graph
    (falls back to disclosure when the graph never links them). Landmark papers usually confirm ideas the
    literature had already mentioned, so first-link is the fair anchor for 'how early could this be found'."""
    results = []
    graphs = {m: graph_for(m) for m in methods}
    for g in gold:
        if only_tags and g["tag"] not in only_tags:
            continue
        targets = resolve_targets(con, g["targets"])
        for m in methods:
            gr = graphs[m]
            fl = gr.first_link(con, g["a"], targets) if gr else None
            base = fl if (anchor == "first-link" and fl) else g["disclosure"]
            for off in offsets:
                cutoff = cutoff_date(base, off)
                ap = a_papers(con, g["a"], cutoff) if gr is None else set()
                t0 = time.time()
                ranked = REGISTRY[m](con, ap, cutoff, g["kind"], condition_key=g["a"])
                r = rank_of(ranked, targets)
                known = known_at(gr, con, g["a"], cutoff, targets)
                results.append({
                    "tag": g["tag"], "kind": g["kind"], "scored": g.get("scored", True), "method": m,
                    "offset_months": off, "cutoff": cutoff, "anchor": base, "first_link": fl, "disclosure": g["disclosure"],
                    "n_candidates": len(ranked), "representable": representable(con, m, targets),
                    "status": "known" if known else ("ranked" if r else "absent"),
                    "rank": r, "seconds": round(time.time() - t0, 1),
                })
    return {"run_date": db.now(), "methods": methods, "offsets": list(offsets), "anchor": anchor, "results": results,
            "summary": summarize(results), "summary_representable": summarize(results, only_representable=True)}


def summarize(results: list[dict], only_representable: bool = False) -> dict:
    out: dict = {}
    for m in sorted({r["method"] for r in results}):
        for off in sorted({r["offset_months"] for r in results}):
            rows = [r for r in results if r["method"] == m and r["offset_months"] == off and r["scored"]
                    and r.get("status") != "known" and (r.get("representable", True) or not only_representable)]
            if not rows:
                continue
            rr = [1 / r["rank"] if r["rank"] else 0.0 for r in rows]
            out[f"{m}@{off}m"] = {
                "n": len(rows), "mrr": round(sum(rr) / len(rows), 4),
                **{f"hits@{k}": sum(1 for r in rows if r["rank"] and r["rank"] <= k) for k in KS},
                "median_rank": sorted(r["rank"] or 10**9 for r in rows)[len(rows) // 2],
            }
    return out


def lead_time(results: list[dict], k: int = 50) -> dict:
    """Per (tag, method): the largest offset at which rank <= k."""
    out: dict = {}
    for r in results:
        if r["rank"] and r["rank"] <= k:
            key = (r["tag"], r["method"])
            out[key] = max(out.get(key, -1), r["offset_months"])
    return {f"{t}|{m}": v for (t, m), v in out.items()}


def to_markdown(res: dict, k: int = 50) -> str:
    lines = [f"# Backtest {res['run_date']}", "", f"methods: {', '.join(res['methods'])}; offsets in months before the anchor; anchor = {res.get('anchor', 'disclosure')}", "",
             "Entries whose target was already linked to A before the cutoff are counted as 'known' and excluded from the summaries.", "",
             "## Summary (scored entries only)", "", "| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |", "|---|---|---|---|---|---|---|"]
    for key, s in res["summary"].items():
        lines.append(f"| {key} | {s['n']} | {s['mrr']} | {s['hits@10']} | {s['hits@50']} | {s['hits@200']} | {s['median_rank']} |")
    lines += ["", "## Summary, entries representable in the method's vocabulary only", "", "| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |", "|---|---|---|---|---|---|---|"]
    for key, s in res.get("summary_representable", {}).items():
        lines.append(f"| {key} | {s['n']} | {s['mrr']} | {s['hits@10']} | {s['hits@50']} | {s['hits@200']} | {s['median_rank']} |")
    lines += ["", f"## Lead time (largest offset with rank <= {k})", "", "| tag | " + " | ".join(res["methods"]) + " |", "|---|" + "---|" * len(res["methods"])]
    lt = lead_time(res["results"], k)
    for tag in dict.fromkeys(r["tag"] for r in res["results"]):
        cells = [str(lt.get(f"{tag}|{m}", "-")) for m in res["methods"]]
        lines.append(f"| {tag} | " + " | ".join(cells) + " |")
    lines += ["", "## All ranks", "", "| tag | method | offset | cutoff | anchor | first link | disclosure | candidates | repr. | status | rank | s |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in res["results"]:
        lines.append(f"| {r['tag']}{'' if r['scored'] else ' (unscored)'} | {r['method']} | {r['offset_months']} | {r['cutoff']} | {r.get('anchor', '')} | {r.get('first_link') or '-'} | {r.get('disclosure', '')} | {r['n_candidates']} | {'y' if r.get('representable') else 'n'} | {r.get('status', '')} | {r['rank'] or '-'} | {r['seconds']} |")
    return "\n".join(lines) + "\n"


def store(con, res: dict, note: str = "") -> int:
    con.execute("""CREATE TABLE IF NOT EXISTS backtests (id INTEGER PRIMARY KEY, run_date TEXT, methods TEXT, offsets TEXT, summary TEXT, results TEXT, note TEXT)""")
    cur = con.execute("INSERT INTO backtests (run_date, methods, offsets, summary, results, note) VALUES (?,?,?,?,?,?)",
                      (res["run_date"], json.dumps(res["methods"]), json.dumps(res["offsets"]), json.dumps(res["summary"]), json.dumps(res["results"]), note))
    con.commit()
    return cur.lastrowid
