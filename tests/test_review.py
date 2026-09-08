from mr import db
from mr import review as R


def test_dossier_and_review_roundtrip(tmp_path):
    con = db.connect(tmp_path / "m.sqlite")
    db.init(con)
    from mr.discover import SCHEMA
    con.executescript(SCHEMA)
    e = db.entity_id(con, "chemical", "ncbi_mesh", "D1", "drugX")
    pid, _ = db.upsert_paper(con, {"epmc_id": "MED:11", "pmid": "11", "pub_date": "2023-05-01", "title": "DrugX in fatigue", "journal": "J"})
    con.execute("INSERT INTO paper_conditions VALUES (?,?,?)", (pid, "mecfs", "t"))
    con.execute("INSERT INTO paper_entities VALUES (?,?,?,?)", (pid, e, "mesh", 1))
    run_id = con.execute("INSERT INTO discover_runs (condition_key, kind, method, cutoff, n_candidates, created, note) VALUES ('pasc','treatment','m','2026-01-01',1,'now','')").lastrowid
    hid = con.execute("""INSERT INTO hypotheses (run_id, condition_key, kind, method, cutoff, entity_ref, name, rank, score, n_intermediates, n_docs, evidence, notes, created)
                         VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                      (run_id, "pasc", "treatment", "m", "2026-01-01", "ncbi_mesh:D1", "drugX", 1, 2.0, 1, 3,
                       '{"intermediates":[{"x":"ncbi_mesh:X","x_name":"gene X","n_docs":3,"sample_docs":[11, 999]}]}',
                       '{"mentions":{"abstract":0,"fulltext":2,"mesh":0},"trials":0}', "now")).lastrowid
    con.commit()
    d = R.dossier(con, hid)
    assert d["candidate"] == "drugX" and d["intermediates"][0]["sample_papers"][0].startswith("PMID 11 (2023-05-01, J): DrugX")
    assert "not in local corpus" in d["intermediates"][0]["sample_papers"][1]
    assert d["sister_literature_counts"] == [{"condition": "mecfs", "papers": 1}]
    md = R.to_markdown(d)
    assert "gene X" in md and "mecfs: 1 papers" in md
    R.add_review(con, hid, "generator", "plausible", 0.6, "claim...")
    rid = R.add_review(con, hid, "critic", "promote", 0.7, "specific mechanism")
    assert rid and con.execute("SELECT status FROM hypotheses WHERE id=?", (hid,)).fetchone()[0] == "promoted"
    assert len(R.dossier(con, hid)["reviews"]) == 2
    # MeSH-graph runs store local paper ids as sample docs
    con.execute("UPDATE hypotheses SET method='abc_transfer_mesh', evidence=? WHERE id=?", ('{"intermediates":[{"x":"ncbi_mesh:X","x_name":"gene X","n_docs":1,"sample_docs":[%d]}]}' % pid, hid))
    con.commit()
    assert R.dossier(con, hid)["intermediates"][0]["sample_papers"][0].startswith("PMID 11 (2023-05-01")
