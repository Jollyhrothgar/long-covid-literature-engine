"""Run a scored method at a cutoff (default today) and store ranked candidates with evidence trails.

This is the first half of the hypothesis loop (docs/discovery-design.md section 4): candidate
generation with provenance. Novelty checks, LLM generation and critique come next and operate on
the rows this writes.
"""

import json
from datetime import date

from mr import db
from mr import graph as G
from mr.methods import REGISTRY
from mr.methods.graph_methods import SISTERS, _setup

SCHEMA = """
CREATE TABLE IF NOT EXISTS hypotheses (
  id INTEGER PRIMARY KEY,
  run_id INTEGER, condition_key TEXT, kind TEXT, method TEXT, cutoff TEXT,
  entity_ref TEXT, name TEXT, rank INTEGER, score REAL,
  n_intermediates INTEGER, n_docs INTEGER,
  evidence TEXT,               -- JSON: top intermediates with counts and sample docs
  status TEXT DEFAULT 'candidate',   -- candidate | novel | proposed | in_trial | established | rejected | promoted
  notes TEXT, created TEXT);
CREATE INDEX IF NOT EXISTS hyp_run ON hypotheses(run_id);
CREATE TABLE IF NOT EXISTS discover_runs (
  id INTEGER PRIMARY KEY, condition_key TEXT, kind TEXT, method TEXT, cutoff TEXT, n_candidates INTEGER, created TEXT, note TEXT);
"""


def graph_for(method: str) -> G.Graph:
    return G.GlobalGraph() if method.endswith("_global") else G.MeshGraph()


def entity_names(con, g: G.Graph, refs: list[str]) -> dict[str, str]:
    out = {}
    for ref in refs:
        dbn, dbid = ref.split(":", 1)
        r = con.execute("SELECT name FROM entities WHERE db=? AND db_id=? AND name IS NOT NULL LIMIT 1", (dbn, dbid)).fetchone()
        if r:
            out[ref] = r[0]
        elif isinstance(g, G.GlobalGraph):
            r2 = g.con.execute("SELECT type FROM gentities WHERE db_id=? LIMIT 1", (dbid,)).fetchone()
            out[ref] = f"{r2[0]}:{dbid}" if r2 else ref
    return out


def explain(g: G.Graph, con, condition_key: str, kind: str, cutoff: str, c_ref: str, x_ids: list[int], top: int = 6) -> dict:
    """Top intermediates connecting the candidate to A's (and sisters') literature, with sample doc ids."""
    c_ids = g.resolve_refs({c_ref})
    if not c_ids:
        return {}
    dc = G.days(cutoff)
    ph = ",".join("?" * len(c_ids))
    rows = []
    for x in x_ids:
        n = g.con.execute(f"""SELECT count(DISTINCT pmid) FROM {g.table}
                              WHERE ((s=? AND o IN ({ph})) OR (o=? AND s IN ({ph}))) AND d < ?""", (x, *c_ids, x, *c_ids, dc)).fetchone()[0]
        if n:
            rows.append((x, n))
    rows.sort(key=lambda r: -r[1])
    out = []
    types = g.types([x for x, _ in rows[:top]])
    for x, n in rows[:top]:
        t = types.get(x)
        xref = g.ref_of(t) if t else str(x)
        docs = [r[0] for r in g.con.execute(f"""SELECT DISTINCT pmid FROM {g.table}
                    WHERE ((s=? AND o IN ({ph})) OR (o=? AND s IN ({ph}))) AND d < ? ORDER BY d DESC LIMIT 3""", (x, *c_ids, x, *c_ids, dc))]
        out.append({"x": xref, "x_name": entity_names(con, g, [xref]).get(xref, xref), "n_docs": n, "sample_docs": docs})
    return {"intermediates": out}


def run(con, condition_key: str, kind: str, method: str, cutoff: str | None = None, top: int = 100, note: str = "") -> tuple[int, list[dict]]:
    con.executescript(SCHEMA)
    cutoff = cutoff or date.today().isoformat()
    ranked = REGISTRY[method](con, set(), cutoff, kind, condition_key=condition_key)
    g = graph_for(method)
    transfer = "transfer" in method
    _, _, x_ids, _ = _setup(g, con, cutoff, condition_key, 300, 2, transfer)
    names = entity_names(con, g, [r for r, _ in ranked[:top]])
    run_id = con.execute("INSERT INTO discover_runs (condition_key, kind, method, cutoff, n_candidates, created, note) VALUES (?,?,?,?,?,?,?)",
                         (condition_key, kind, method, cutoff, len(ranked), db.now(), note)).lastrowid
    rows = []
    for i, (ref, score) in enumerate(ranked[:top], 1):
        ev = explain(g, con, condition_key, kind, cutoff, ref, x_ids) if x_ids else {}
        n_x = len(ev.get("intermediates", []))
        n_docs = sum(e["n_docs"] for e in ev.get("intermediates", []))
        con.execute("""INSERT INTO hypotheses (run_id, condition_key, kind, method, cutoff, entity_ref, name, rank, score, n_intermediates, n_docs, evidence, created)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (run_id, condition_key, kind, method, cutoff, ref, names.get(ref, ref), i, float(score), n_x, n_docs, json.dumps(ev), db.now()))
        rows.append({"rank": i, "ref": ref, "name": names.get(ref, ref), "score": score, "evidence": ev})
    con.commit()
    return run_id, rows


def to_markdown(condition_key: str, kind: str, method: str, cutoff: str, rows: list[dict], sisters: list[str]) -> str:
    lines = [f"# Discovery run: {condition_key} / {kind} / {method} @ {cutoff}", "",
             f"Candidates not yet linked to {condition_key} in this graph, ranked by {method}. "
             f"Intermediates drawn from {condition_key}" + (f" plus sister literatures ({', '.join(sisters)})" if sisters else "") + ".", "",
             "These are unreviewed candidates with provenance, not findings. Next steps per row: novelty check "
             "(full-text co-occurrence, ClinicalTrials.gov), generation and critique.", "",
             "| rank | candidate | score | via (top intermediates: name, docs) |", "|---|---|---|---|"]
    for r in rows:
        via = "; ".join(f"{e['x_name']} ({e['n_docs']})" for e in r["evidence"].get("intermediates", [])[:4])
        lines.append(f"| {r['rank']} | {r['name']} `{r['ref']}` | {r['score']:.3g} | {via} |")
    return "\n".join(lines) + "\n"
