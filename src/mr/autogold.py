"""Automatic 'emerging link' gold: for a condition A, each entity's first co-mention date in A's literature.

Standard LBD time-slice evaluation: a link that first appears at date D is a
target for cutoffs before D. Complements the hand-curated landmark set with
many more, less glamorous targets, so summary metrics are not dominated by a
dozen events. Requires the A literature to be annotated (paper_entities).
"""

import json

from mr.methods.baselines import types_for


def emerging_links(con, condition_key: str, kind: str, min_papers_total: int = 5, first_after: str = "2021-01-01",
                   min_prior_papers_outside_a: int = 20, source: str = "mesh", min_date: str | None = None) -> list[dict]:
    """Entities whose first co-mention with A's literature is at or after `first_after`, that later
    accumulate at least `min_papers_total` A papers, and that already had literature elsewhere
    (so the method had something to reason from). `source` picks the entity layer: 'mesh' (curated
    headings, clean) or 'pubtator' (title/abstract) or 'pubtator_full' (full text, noisy)."""
    types = types_for(kind)
    floor = min_date or con.execute("SELECT min_date FROM conditions WHERE key=?", (condition_key,)).fetchone()[0] or "1900-01-01"
    q = f"""
    WITH a AS (SELECT DISTINCT pc.paper_id FROM paper_conditions pc JOIN papers p ON p.id = pc.paper_id
               WHERE pc.condition_key = ? AND p.pub_date >= ?),
    firsts AS (
      SELECT pe.entity_id, min(p.pub_date) first_date, count(DISTINCT pe.paper_id) n_a
      FROM paper_entities pe JOIN a ON a.paper_id = pe.paper_id JOIN papers p ON p.id = pe.paper_id
      WHERE p.pub_date IS NOT NULL AND pe.source = ? GROUP BY pe.entity_id)
    SELECT f.entity_id, e.type, e.db, e.db_id, e.name, f.first_date, f.n_a,
           (SELECT count(DISTINCT pe2.paper_id) FROM paper_entities pe2 JOIN papers p2 ON p2.id = pe2.paper_id
            WHERE pe2.entity_id = f.entity_id AND pe2.source = ? AND p2.pub_date < f.first_date
              AND pe2.paper_id NOT IN (SELECT paper_id FROM a)) n_prior_outside
    FROM firsts f JOIN entities e ON e.id = f.entity_id
    WHERE f.first_date >= ? AND f.n_a >= ? AND e.type IN ({','.join('?' * len(types))})
    ORDER BY f.n_a DESC"""
    out = []
    for r in con.execute(q, (condition_key, floor, source, source, first_after, min_papers_total, *types)):
        if r["n_prior_outside"] < min_prior_papers_outside_a:
            continue
        out.append({
            "tag": f"auto_{condition_key}_{r['db_id']}", "a": condition_key, "kind": kind, "auto": True,
            "disclosure": r["first_date"], "targets": [f"{r['db']}:{r['db_id']}"], "target_names": [r["name"]],
            "n_a_papers_total": r["n_a"], "n_prior_outside_a": r["n_prior_outside"],
        })
    return out


def write(entries: list[dict], path) -> None:
    path.write_text(json.dumps({"_doc": "auto-generated emerging-link gold; see mr/autogold.py", "entries": entries}, indent=1))
