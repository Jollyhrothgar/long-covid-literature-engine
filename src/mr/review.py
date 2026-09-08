"""Evidence dossiers and review verdicts for hypotheses: the CLI surface the Claude Code skills use."""

import json

from mr import db

SCHEMA = """
CREATE TABLE IF NOT EXISTS hypothesis_reviews (
  id INTEGER PRIMARY KEY, hypothesis_id INTEGER, role TEXT,      -- generator | critic | human
  verdict TEXT,                                                  -- plausible | weak | reject | promote | needs_evidence
  confidence REAL, text TEXT, created TEXT);
CREATE INDEX IF NOT EXISTS hr_hyp ON hypothesis_reviews(hypothesis_id);
"""


def paper_line(con, doc: int | str, by: str = "pmid") -> str:
    """by='pmid' for relation-graph evidence (PubMed ids); by='id' for MeSH-graph evidence (local paper ids)."""
    col = "id" if by == "id" else "pmid"
    r = con.execute(f"SELECT pmid, pub_date, title, journal, is_preprint, epmc_id FROM papers WHERE {col}=? LIMIT 1", (str(doc) if col == "pmid" else int(doc),)).fetchone()
    if not r:
        return f"PMID {doc} (not in local corpus)"
    flag = " [preprint]" if r[4] else ""
    ident = f"PMID {r[0]}" if r[0] else r[5]
    return f"{ident} ({r[1]}, {r[3] or 'n/a'}){flag}: {r[2]}"


def dossier(con, hyp_id: int) -> dict:
    con.executescript(SCHEMA)
    h = con.execute("""SELECT h.*, r.method AS run_method, r.note AS run_note FROM hypotheses h JOIN discover_runs r ON r.id = h.run_id WHERE h.id=?""", (hyp_id,)).fetchone()
    if not h:
        raise SystemExit(f"no hypothesis #{hyp_id}")
    ev = json.loads(h["evidence"] or "{}")
    notes = json.loads(h["notes"] or "{}")
    dbn, dbid = h["entity_ref"].split(":", 1)
    ids = [r[0] for r in con.execute("SELECT id FROM entities WHERE db=? AND db_id=?", (dbn, dbid))]
    ph = ",".join("?" * len(ids)) if ids else "NULL"
    about = con.execute(f"""SELECT DISTINCT p.pmid, p.pub_date, p.title FROM papers p JOIN paper_entities pe ON pe.paper_id = p.id
                            JOIN paper_conditions pc ON pc.paper_id = p.id
                            WHERE pc.condition_key=? AND pe.entity_id IN ({ph}) AND pe.source IN ('pubtator','mesh') AND p.pmid IS NOT NULL
                            ORDER BY p.pub_date DESC LIMIT 8""", (h["condition_key"], *ids)).fetchall() if ids else []
    sister = con.execute(f"""SELECT pc.condition_key, count(DISTINCT p.id) FROM papers p JOIN paper_entities pe ON pe.paper_id = p.id
                             JOIN paper_conditions pc ON pc.paper_id = p.id
                             WHERE pc.condition_key != ? AND pe.entity_id IN ({ph}) AND pe.source IN ('pubtator','mesh')
                             GROUP BY pc.condition_key ORDER BY 2 DESC LIMIT 8""", (h["condition_key"], *ids)).fetchall() if ids else []
    by = "id" if h["method"].endswith("_mesh") else "pmid"
    for x in ev.get("intermediates", []):
        x["sample_papers"] = [paper_line(con, p, by) for p in x.get("sample_docs", [])]
    reviews = [dict(r) for r in con.execute("SELECT role, verdict, confidence, text, created FROM hypothesis_reviews WHERE hypothesis_id=? ORDER BY id", (hyp_id,))]
    return {
        "id": h["id"], "condition": h["condition_key"], "kind": h["kind"], "method": h["method"], "cutoff": h["cutoff"],
        "candidate": h["name"], "ref": h["entity_ref"], "rank": h["rank"], "score": h["score"], "status": h["status"],
        "novelty": notes, "intermediates": ev.get("intermediates", []),
        "condition_papers_about_candidate": [{"pmid": r[0], "date": r[1], "title": r[2]} for r in about],
        "sister_literature_counts": [{"condition": r[0], "papers": r[1]} for r in sister],
        "reviews": reviews,
    }


def to_markdown(d: dict) -> str:
    L = [f"# Hypothesis #{d['id']}: {d['candidate']} for {d['condition']} ({d['kind']})", "",
         f"ref {d['ref']}; method {d['method']}; cutoff {d['cutoff']}; rank {d['rank']}; score {d['score']:.3g}; status **{d['status']}**", ""]
    m = d["novelty"].get("mentions") if d["novelty"] else None
    if m:
        L += [f"Corpus mentions in {d['condition']} papers: abstract {m['abstract']}, full text {m['fulltext']}, MeSH {m['mesh']}; ClinicalTrials.gov trials: {d['novelty'].get('trials')}", ""]
    L += ["## Evidence paths (intermediate, docs linking it to the candidate before cutoff)", ""]
    for x in d["intermediates"]:
        L.append(f"- **{x['x_name']}** ({x['x']}), {x['n_docs']} docs")
        for p in x.get("sample_papers", []):
            L.append(f"  - {p}")
    if d["condition_papers_about_candidate"]:
        L += ["", f"## {d['condition']} papers already about the candidate (title/abstract or MeSH)", ""]
        L += [f"- {p['date']} PMID {p['pmid']}: {p['title']}" for p in d["condition_papers_about_candidate"]]
    if d["sister_literature_counts"]:
        L += ["", "## Where else the candidate appears", ""]
        L += [f"- {s['condition']}: {s['papers']} papers" for s in d["sister_literature_counts"]]
    if d["reviews"]:
        L += ["", "## Reviews", ""]
        for r in d["reviews"]:
            L.append(f"- [{r['role']}] **{r['verdict']}** (confidence {r['confidence']}) {r['created']}\n\n  {r['text']}")
    return "\n".join(L) + "\n"


def add_review(con, hyp_id: int, role: str, verdict: str, confidence: float | None, text: str) -> int:
    con.executescript(SCHEMA)
    rid = con.execute("INSERT INTO hypothesis_reviews (hypothesis_id, role, verdict, confidence, text, created) VALUES (?,?,?,?,?,?)",
                      (hyp_id, role, verdict, confidence, text, db.now())).lastrowid
    if verdict in ("reject", "promote"):
        con.execute("UPDATE hypotheses SET status=? WHERE id=?", ("rejected" if verdict == "reject" else "promoted", hyp_id))
    con.commit()
    return rid
