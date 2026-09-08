import json

from mr import db
from mr import graph as G
from mr.methods import REGISTRY


def _trees(con, ui_to_tree: dict[str, str]):
    import json as _json
    con.executemany("INSERT OR REPLACE INTO mesh_descriptors (ui, name, tree_numbers, entry_terms, pharm_actions) VALUES (?,?,?,?,?)",
                    [(ui, ui, _json.dumps([tree]), None, '["Anti-Inflammatory Agents"]' if tree.startswith("D") else None) for ui, tree in ui_to_tree.items()])


def test_mesh_graph_abc_recovers_planted_link(tmp_path, monkeypatch):
    monkeypatch.setattr(G, "MESH_DB", tmp_path / "mg.sqlite")
    monkeypatch.setattr(db.config, "DB_PATH", tmp_path / "m.sqlite")
    con = db.connect(tmp_path / "m.sqlite")
    db.init(con)
    con.execute("UPDATE conditions SET min_date=NULL WHERE key='pasc'")
    ea = db.entity_id(con, "disease", "ncbi_mesh", "DA", "A")
    ex = db.entity_id(con, "chemical", "ncbi_mesh", "DX", "X")
    ec = db.entity_id(con, "gene", "ncbi_mesh", "DC", "target")
    ez = db.entity_id(con, "chemical", "ncbi_mesh", "DZ", "unrelated")
    _trees(con, {"DA": "C01", "DX": "D02", "DC": "D12", "DZ": "D02"})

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
    g = G.MeshGraph()
    assert g.first_link(con, "pasc", {"ncbi_mesh:DC"}) == "2021-01-01"  # only one linking paper: falls back to it
    assert g.first_link(con, "pasc", {"ncbi_mesh:DZ"}) is None
    from mr import backtest as bt
    gold = [{"tag": "planted", "a": "pasc", "kind": "mechanism", "disclosure": "2021-06-01", "targets": ["ncbi_mesh:DC"], "target_names": ["target"]}]
    res = bt.run(con, gold, ["abc_mesh"], offsets=(0, 6), anchor="first-link")
    by_off = {r["offset_months"]: r for r in res["results"]}
    assert by_off[0]["cutoff"] == "2021-01-01" and by_off[0]["status"] == "ranked"  # the one linking doc is ON the cutoff, not before
    assert by_off[6]["cutoff"] == "2020-07-01" and by_off[6]["status"] == "ranked" and by_off[6]["rank"] == 1
    res2 = bt.run(con, gold, ["abc_mesh"], offsets=(0,), anchor="disclosure")
    assert res2["results"][0]["status"] == "known"


def test_kth_date_ignores_single_outlier():
    from datetime import date
    from mr import graph as G
    e = date(1970, 1, 1).toordinal()
    rows = [(1, date(2007, 4, 20).toordinal() - e), (2, date(2021, 3, 1).toordinal() - e), (3, date(2021, 5, 1).toordinal() - e), (4, date(2021, 9, 1).toordinal() - e)]
    assert G._kth_date(rows) == "2021-05-01"
    assert G._kth_date(rows[:1]) == "2007-04-20"
    assert G._kth_date([]) is None


def test_transfer_finds_link_only_reachable_via_sister_literature(tmp_path, monkeypatch):
    """A's own literature before cutoff is empty; sister condition papers mention X and X-C. Transfer must rank C."""
    monkeypatch.setattr(G, "MESH_DB", tmp_path / "mg.sqlite")
    monkeypatch.setattr(db.config, "DB_PATH", tmp_path / "m.sqlite")
    con = db.connect(tmp_path / "m.sqlite")
    db.init(con)
    con.execute("UPDATE conditions SET min_date=NULL WHERE key='pasc'")
    ex = db.entity_id(con, "chemical", "ncbi_mesh", "DX", "X")
    ec = db.entity_id(con, "gene", "ncbi_mesh", "DC", "target")
    ef = db.entity_id(con, "disease", "ncbi_mesh", "DF", "filler")
    _trees(con, {"DX": "D02", "DC": "D12", "DF": "C01"})

    def paper(i, cond, ents, d):
        pid, _ = db.upsert_paper(con, {"epmc_id": f"MED:{i}", "pub_date": d, "mesh_headings": "[]"})
        if cond:
            con.execute("INSERT INTO paper_conditions VALUES (?,?,?)", (pid, cond, "t"))
        for e in ents:
            con.execute("INSERT INTO paper_entities VALUES (?,?,?,?)", (pid, e, "mesh", 1))

    for i in range(3):
        paper(i, "mecfs", [ex, ef], "2015-01-01")       # sister literature knows X
    for i in range(10, 14):
        paper(i, None, [ex, ec], "2016-01-01")          # background links X to C
    paper(30, "pasc", [ef, ec], "2021-06-01")           # PASC links C later
    con.commit()
    G.build_mesh_graph(con)
    plain = REGISTRY["abc_mesh"](con, set(), "2020-06-01", "mechanism", condition_key="pasc")
    assert plain == []  # no PASC literature yet, nothing to reason from
    transfer = REGISTRY["abc_transfer_mesh"](con, set(), "2020-06-01", "mechanism", condition_key="pasc")
    assert transfer and transfer[0][0] == "ncbi_mesh:DC"
    pop_t = REGISTRY["popularity_transfer_mesh"](con, set(), "2020-06-01", "mechanism", condition_key="pasc")
    assert "ncbi_mesh:DX" in [r for r, _ in pop_t]


def test_xok_tree_filter():
    assert G._xok("Fibrin", ["D05.750.078.410", "D12.776.124.125.500"]) == 1
    assert G._xok("Treatment Outcome", ["E01.789.800", "N04.761.559.590.800", "N05.715.360.575.575.800"]) == 0
    assert G._xok("Humans", ["B01.050.150.900.649.313.988.400.112.400.400"]) == 0
    assert G._xok("Magnetic Resonance Imaging", ["E01.370.350.825.500"]) == 0
    assert G._xok("Mitochondria", ["A11.284.430.214.190.875"]) == 1
    assert G._xok("Blood-Brain Barrier", ["A08.186.211.180", "G07.203.300"]) == 1
    assert G._xok("Unknown", []) == 0
