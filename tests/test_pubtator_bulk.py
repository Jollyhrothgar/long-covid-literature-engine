import gzip

from mr.sources import pubtator_bulk as pb


def test_load_and_interpolate(tmp_path, monkeypatch):
    monkeypatch.setattr(pb, "GLOBAL_DB", tmp_path / "g.sqlite")
    gz = tmp_path / "rel.gz"
    with gzip.open(gz, "wt") as f:
        f.write("100\ttreat\tChemical|MESH:D000001\tDisease|MESH:D000002\n")
        f.write("200\tassociate\tGene|1234\tDisease|MESH:D000002\n")
        f.write("300\ttreat\tChemical|MESH:D000001\tDisease|MESH:D000002\n")
    con = pb.connect()
    assert pb.load_relations(con, gz) == 3
    st = pb.stats(con)
    assert st["relations"] == 3 and st["entities"] == 3 and st["predicates"] == {"treat": 2, "associate": 1}
    assert con.execute("SELECT type, db_id FROM gentities WHERE db_id='D000001'").fetchone() == ("chemical", "D000001")
    con.executemany("INSERT INTO pmid_dates VALUES (?,?,1)", [(100, "2000-01-01"), (300, "2002-01-01")])
    con.commit()
    lk = pb.DateLookup(con)
    assert lk(100) == "2000-01-01"
    assert lk(200) == "2001-01-01"
    assert lk(999) == "2002-01-01"
    assert pb.materialise_dates(con) == 1
    assert con.execute("SELECT pub_date, exact FROM pmid_dates WHERE pmid=200").fetchone() == ("2001-01-01", 0)
