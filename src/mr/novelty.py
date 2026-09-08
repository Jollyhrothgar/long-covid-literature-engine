"""Novelty check for stored hypotheses (docs/discovery-design.md section 4, step 1).

Absence from the relation graph is not novelty. For each candidate we count, in the local corpus:
  - PASC papers mentioning it in title/abstract (PubTator, source 'pubtator') and in full text ('pubtator_full'),
  - PASC papers indexed with it as a MeSH heading,
and query ClinicalTrials.gov for trials of the drug in the condition. Status:
  in_trial     at least one registered trial for the condition
  established  ESTABLISHED_MIN+ PASC papers are *about* it (title/abstract or MeSH heading)
  proposed     some PASC paper is about it, or it is named in FULLTEXT_MIN+ PASC full texts
  novel        otherwise (at most a couple of passing full-text mentions)
"""

import json

from mr import config, db, http

ESTABLISHED_MIN = 5   # papers about the drug (abstract-level or MeSH)
FULLTEXT_MIN = 3      # passing full-text mentions needed to count as 'proposed'
CT_URL = "https://clinicaltrials.gov/api/v2/studies"
CT_TERMS = {"pasc": "long COVID OR post-acute COVID OR PASC OR post-COVID condition", "mecfs": "chronic fatigue syndrome OR myalgic encephalomyelitis"}


def corpus_mentions(con, condition_key: str, ref: str) -> dict:
    dbn, dbid = ref.split(":", 1)
    ids = [r[0] for r in con.execute("SELECT id FROM entities WHERE db=? AND db_id=?", (dbn, dbid))]
    if not ids:
        return {"abstract": 0, "fulltext": 0, "mesh": 0}
    ph = ",".join("?" * len(ids))
    out = {}
    for label, sources in (("abstract", ("pubtator",)), ("fulltext", ("pubtator_full",)), ("mesh", ("mesh",))):
        sp = ",".join("?" * len(sources))
        out[label] = con.execute(f"""SELECT count(DISTINCT pe.paper_id) FROM paper_entities pe
                                     JOIN paper_conditions pc ON pc.paper_id = pe.paper_id
                                     WHERE pc.condition_key = ? AND pe.entity_id IN ({ph}) AND pe.source IN ({sp})""",
                                 (condition_key, *ids, *sources)).fetchone()[0]
    return out


def trials(condition_key: str, drug_name: str) -> int | None:
    cond = CT_TERMS.get(condition_key)
    if not cond or not drug_name:
        return None
    r = http.get(CT_URL, params={"query.cond": cond, "query.intr": drug_name, "countTotal": "true", "pageSize": 1})
    if r.status_code != 200:
        return None
    return r.json().get("totalCount")


def classify(m: dict, n_trials: int | None) -> str:
    if n_trials:
        return "in_trial"
    about = m["abstract"] + m["mesh"]
    if about >= ESTABLISHED_MIN:
        return "established"
    if about > 0 or m["fulltext"] >= FULLTEXT_MIN:
        return "proposed"
    return "novel"


def run(con, run_id: int, check_trials: bool = True, progress=None) -> dict:
    rows = con.execute("SELECT id, condition_key, entity_ref, name FROM hypotheses WHERE run_id=? ORDER BY rank", (run_id,)).fetchall()
    counts: dict[str, int] = {}
    for i, (hid, cond, ref, name) in enumerate(rows, 1):
        m = corpus_mentions(con, cond, ref)
        n_tr = trials(cond, name.split(" `")[0]) if check_trials else None
        status = classify(m, n_tr)
        counts[status] = counts.get(status, 0) + 1
        con.execute("UPDATE hypotheses SET status=?, notes=? WHERE id=?",
                    (status, json.dumps({"mentions": m, "trials": n_tr, "checked": db.now()}), hid))
        if i % 10 == 0:
            con.commit()
            if progress:
                progress(i, len(rows))
    con.commit()
    return counts


def to_markdown(con, run_id: int) -> str:
    r = con.execute("SELECT condition_key, kind, method, cutoff FROM discover_runs WHERE id=?", (run_id,)).fetchone()
    lines = [f"# Novelty-checked candidates: {r[0]} / {r[1]} / {r[2]} @ {r[3]} (run #{run_id})", "",
             f"in_trial = ClinicalTrials.gov lists a trial for the condition; established = {ESTABLISHED_MIN}+ PASC papers are about it "
             f"(title/abstract or MeSH); proposed = some PASC paper is about it or {FULLTEXT_MIN}+ full texts name it; "
             "novel = at most passing full-text mentions. Corpus counts: title/abstract, full text, MeSH heading.", "",
             "| rank | candidate | status | PASC mentions (abs / full / mesh) | trials | via |", "|---|---|---|---|---|---|"]
    for row in con.execute("SELECT rank, name, entity_ref, status, notes, evidence FROM hypotheses WHERE run_id=? ORDER BY rank", (run_id,)):
        n = json.loads(row[4] or "{}")
        m = n.get("mentions", {})
        via = "; ".join(f"{e['x_name']} ({e['n_docs']})" for e in json.loads(row[5] or "{}").get("intermediates", [])[:3])
        lines.append(f"| {row[0]} | {row[1]} `{row[2]}` | **{row[3]}** | {m.get('abstract', '-')} / {m.get('fulltext', '-')} / {m.get('mesh', '-')} | {n.get('trials', '-')} | {via} |")
    return "\n".join(lines) + "\n"
