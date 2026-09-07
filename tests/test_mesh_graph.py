import json

from mr import db
from mr import graph as G
from mr.methods import REGISTRY


def test_mesh_graph_abc_recovers_planted_link(tmp_path, monkeypatch):
    monkeypatch.setattr(G, "MESH_DB", tmp_path / "mg.sqlite")
    monkeypatch.setattr(db.config, "DB_PATH", tmp_path / "m.sqlite")
    con = db.connect(tmp_path / "m.sqlite")
    db.init(con)
    ea = db.entity_id(con, "disease", "ncbi_mesh", "DA", "A")
    ex = db.entity_id(con, "chemical", "ncbi_mesh", "DX", "X")
    ec = db.entity_id(con, "gene", "ncbi_mesh", "DC", "target")
    ez = db.entity_id(con, "chemical", "ncbi_mesh", "DZ", "unrelated")

    def paper(i, cond, ents, d):
        pid, _ = db.upsert_paper(con, {"epmc_id": f"MED:{i}", "pub_date": d, "mesh_headings": json.dumps([])})
        if cond:
            con.execute("INSERT INTO paper_conditions VALUES (?,?,?)", (pid, cond, "t"))
        for e in ents:
            con.execute("INSERT INTO paper_entities VALUES (?,?,?,?)", (pid, e, "mesh", 1))

    for i in range(3):
        paper(i, "pasc", [ea, ex], "2019-01-01")
    for i in range(10, 14):
        paper(i, None, [ex, ec], "2019-06-01")
    paper(30, "pasc", [ea, ec], "2021-01-01")  # the later discovery
    paper(40, None, [ez], "2019-01-01")
    con.commit()
    assert G.build_mesh_graph(con) > 0
    ranked = REGISTRY["abc_mesh"](con, set(), "2020-01-01", "mechanism", condition_key="pasc")
    assert ranked and ranked[0][0] == "ncbi_mesh:DC"
    late = REGISTRY["abc_mesh"](con, set(), "2022-01-01", "mechanism", condition_key="pasc")
    assert all(r != "ncbi_mesh:DC" for r, _ in late)
    pop = REGISTRY["popularity_mesh"](con, set(), "2020-01-01", "mechanism", condition_key="pasc")
    assert isinstance(pop, list)
