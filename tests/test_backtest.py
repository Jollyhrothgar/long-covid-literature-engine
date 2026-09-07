import json
from pathlib import Path

from mr import backtest as bt
from mr import db
from mr.methods import REGISTRY


def test_cutoff_date_month_arithmetic():
    assert bt.cutoff_date("2024-01-19", 0) == "2024-01-19"
    assert bt.cutoff_date("2024-01-19", 6) == "2023-07-19"
    assert bt.cutoff_date("2024-01-31", 12) == "2023-01-28"
    assert bt.cutoff_date("2021-08-23", 36) == "2018-08-23"


def test_rank_and_summary():
    ranked = [("m:5", 3.0), ("m:7", 2.0), ("m:9", 1.0)]
    assert bt.rank_of(ranked, {"m:9"}) == 3
    assert bt.rank_of(ranked, {"m:42"}) is None
    res = [{"tag": "t", "method": "m", "offset_months": 0, "scored": True, "status": "ranked", "rank": 2},
           {"tag": "u", "method": "m", "offset_months": 0, "scored": True, "status": "absent", "rank": None},
           {"tag": "v", "method": "m", "offset_months": 0, "scored": False, "status": "ranked", "rank": 1},
           {"tag": "w", "method": "m", "offset_months": 0, "scored": True, "status": "known", "rank": None}]
    s = bt.summarize(res)["m@0m"]
    assert s["n"] == 2 and s["mrr"] == 0.25 and s["hits@10"] == 1


def test_gold_file_is_well_formed():
    g = json.loads((Path(__file__).parents[1] / "gold" / "pasc_discoveries.json").read_text())["entries"]
    assert len(g) >= 12
    for e in g:
        assert e["kind"] in ("mechanism", "treatment")
        assert len(e["disclosure"]) == 10
        assert all(":" in t for t in e["targets"])
        assert len(e["targets"]) == len(e["target_names"])


def test_abc_recovers_planted_link(tmp_path):
    """A-papers mention X; non-A papers link X to C. ABC must rank C first; popularity must not necessarily."""
    con = db.connect(tmp_path / "t.sqlite")
    db.init(con)
    ex = db.entity_id(con, "disease", "ncbi_mesh", "X1", "X")
    ec = db.entity_id(con, "chemical", "ncbi_mesh", "C1", "target")
    ed = db.entity_id(con, "chemical", "ncbi_mesh", "D1", "decoy popular")
    def paper(i, cond, ents, date="2020-01-01"):
        pid, _ = db.upsert_paper(con, {"epmc_id": f"MED:{i}", "pub_date": date})
        if cond:
            con.execute("INSERT INTO paper_conditions VALUES (?,?,?)", (pid, cond, "test"))
        for e in ents:
            con.execute("INSERT INTO paper_entities VALUES (?,?,?,?)", (pid, e, "test", 1))
        return pid
    for i in range(3):
        paper(i, "pasc", [ex])
    for i in range(10, 14):
        paper(i, None, [ex, ec])
    for i in range(20, 30):
        paper(i, None, [ed])
    con.commit()
    ap = bt.a_papers(con, "pasc", "2021-01-01")
    assert len(ap) == 3
    abc = REGISTRY["abc"](con, ap, "2021-01-01", "treatment", condition_key="pasc")
    assert abc and abc[0][0] == "ncbi_mesh:C1"
    pop = REGISTRY["popularity"](con, ap, "2021-01-01", "treatment", condition_key="pasc")
    assert pop[0][0] == "ncbi_mesh:D1"
