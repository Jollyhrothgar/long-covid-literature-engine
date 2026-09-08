import json

from mr import db
from mr import graph as G
from mr import discover as D


def test_discover_stores_candidates_with_evidence(tmp_path, monkeypatch):
    monkeypatch.setattr(G, "MESH_DB", tmp_path / "mg.sqlite")
    monkeypatch.setattr(db.config, "DB_PATH", tmp_path / "m.sqlite")
    con = db.connect(tmp_path / "m.sqlite")
    db.init(con)
    con.execute("UPDATE conditions SET min_date=NULL WHERE key='pasc'")
    ex = db.entity_id(con, "chemical", "ncbi_mesh", "DX", "X")
    ec = db.entity_id(con, "chemical", "ncbi_mesh", "DC", "candidate drug")
    ef = db.entity_id(con, "disease", "ncbi_mesh", "DF", "filler")
    con.executemany("INSERT OR REPLACE INTO mesh_descriptors (ui, name, tree_numbers, entry_terms, pharm_actions) VALUES (?,?,?,?,?)",
                    [("DX", "X", '["D02"]', None, None), ("DC", "candidate drug", '["D02"]', None, '["Antiviral Agents"]'), ("DF", "filler", '["C01"]', None, None)])

    def paper(i, cond, ents, d):
        pid, _ = db.upsert_paper(con, {"epmc_id": f"MED:{i}", "pub_date": d, "mesh_headings": "[]"})
        if cond:
            con.execute("INSERT INTO paper_conditions VALUES (?,?,?)", (pid, cond, "t"))
        for e in ents:
            con.execute("INSERT INTO paper_entities VALUES (?,?,?,?)", (pid, e, "mesh", 1))

    for i in range(3):
        paper(i, "pasc", [ex, ef], "2022-01-01")
    for i in range(10, 14):
        paper(i, None, [ex, ec], "2019-01-01")
    con.commit()
    G.build_mesh_graph(con)
    run_id, rows = D.run(con, "pasc", "treatment", "abc_mesh", "2023-01-01", top=10)
    assert rows and rows[0]["ref"] == "ncbi_mesh:DC" and rows[0]["name"] == "candidate drug"
    ev = rows[0]["evidence"]["intermediates"]
    assert ev and ev[0]["x_name"] == "X" and ev[0]["n_docs"] == 4 and len(ev[0]["sample_docs"]) == 3
    stored = con.execute("SELECT name, rank, status, evidence FROM hypotheses WHERE run_id=?", (run_id,)).fetchone()
    assert stored[0] == "candidate drug" and stored[1] == 1 and stored[2] == "candidate"
    assert json.loads(stored[3])["intermediates"][0]["x"] == "ncbi_mesh:DX"
    md = D.to_markdown("pasc", "treatment", "abc_mesh", "2023-01-01", rows, [])
    assert "candidate drug" in md and "X (4)" in md
