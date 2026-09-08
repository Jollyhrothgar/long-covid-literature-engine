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
    lk = pb.DateLookup(con, bucket=1)
    assert lk(100) == "2000-01-01"
    assert lk(200) == "2001-01-01"
    assert lk(999) == "2002-01-01"
    assert pb.materialise_dates(con) == 1
    assert con.execute("SELECT pub_date, exact FROM pmid_dates WHERE pmid=200").fetchone() == ("2001-01-01", 0)


def test_chain_ignores_outliers():
    pts = [(i * 1000, f"{2000 + i // 10:04d}-01-01") for i in range(100)]  # 10 pmids per year
    pts[35] = (35000, "2030-01-01")  # a mis-dated record
    pts[60] = (60000, "1950-01-01")  # a back-catalogue record
    xs, ys = pb.chain_from_points(sorted(pts), bucket=5)
    assert len(xs) >= 15
    from datetime import date
    assert date.fromordinal(ys[-1]).year == 2009
    assert all(y1 >= y0 for y0, y1 in zip(ys, ys[1:]))


def test_abc_global_recovers_planted_link(tmp_path, monkeypatch):
    """A(disease D_A) -treat- X(chemical) in early papers; X -associate- C(gene) elsewhere; C never linked to A before cutoff."""
    from mr import db
    from mr.methods import REGISTRY

    monkeypatch.setattr(pb, "GLOBAL_DB", tmp_path / "g.sqlite")
    gz = tmp_path / "rel.gz"
    with gzip.open(gz, "wt") as f:
        for pmid in (10, 11, 12):
            f.write(f"{pmid}\ttreat\tChemical|MESH:DX\tDisease|MESH:DA\n")
        for pmid in (20, 21):
            f.write(f"{pmid}\tassociate\tChemical|MESH:DX\tGene|777\n")
        f.write("30\tassociate\tGene|777\tDisease|MESH:DA\n")  # the discovery, after cutoff
        f.write("40\tassociate\tChemical|MESH:DZ\tGene|888\n")  # unrelated
    g = pb.connect()
    pb.load_relations(g, gz)
    g.executemany("INSERT INTO pmid_dates VALUES (?,?,1)", [(10, "2019-01-01"), (11, "2019-02-01"), (12, "2019-03-01"), (20, "2019-06-01"), (21, "2019-07-01"), (30, "2021-01-01"), (40, "2019-01-01")])
    g.commit()
    assert pb.build_dated(g) == 7
    assert g.execute("SELECT count(*) FROM entity_year").fetchone()[0] > 0
    con = db.connect(tmp_path / "m.sqlite")
    db.init(con)
    con.execute("UPDATE conditions SET mesh_id='DA', min_date=NULL WHERE key='pasc'")
    pb.build_dated(g)
    ranked = REGISTRY["abc_global"](con, set(), "2020-01-01", "mechanism", condition_key="pasc")
    assert ranked and ranked[0][0] == "ncbi_gene:777"
    assert all(r != "ncbi_gene:888" for r, _ in ranked)
    late = REGISTRY["abc_global"](con, set(), "2022-01-01", "mechanism", condition_key="pasc")
    assert all(r != "ncbi_gene:777" for r, _ in late), "after the discovery, 777 is known and no longer a candidate"


def test_min_date_floor_ignores_pre_condition_links(tmp_path, monkeypatch):
    """A spurious 1990 'PASC' relation must not make the target 'known' nor set the first-link anchor."""
    from mr import db
    from mr import graph as G

    monkeypatch.setattr(pb, "GLOBAL_DB", tmp_path / "g.sqlite")
    gz = tmp_path / "rel.gz"
    with gzip.open(gz, "wt") as f:
        f.write("5\tassociate\tChemical|MESH:DC\tDisease|MESH:DA\n")   # 1990 noise
        f.write("50\tassociate\tChemical|MESH:DC\tDisease|MESH:DA\n")  # 2021 real
        f.write("51\tassociate\tChemical|MESH:DC\tDisease|MESH:DA\n")
        f.write("52\tassociate\tChemical|MESH:DC\tDisease|MESH:DA\n")
    g = pb.connect()
    pb.load_relations(g, gz)
    g.executemany("INSERT INTO pmid_dates VALUES (?,?,1)", [(5, "1990-01-01"), (50, "2021-03-01"), (51, "2021-04-01"), (52, "2021-05-01")])
    g.commit()
    pb.build_dated(g)
    con = db.connect(tmp_path / "m.sqlite")
    db.init(con)
    con.execute("UPDATE conditions SET mesh_id='DA', min_date='2020-03-01' WHERE key='pasc'")
    gg = G.GlobalGraph()
    assert gg.first_link(con, "pasc", {"ncbi_mesh:DC"}) == "2021-05-01"
    a = gg.a_ids(con, "pasc")
    assert gg.neighbours(a, "2021-01-01", G.min_days(con, "pasc")) == {}
    assert len(gg.neighbours(a, "2021-01-01")) == 1


def test_semantic_last_hop_filters_associate_edges(tmp_path, monkeypatch):
    """X-C1 via 'treat' and X-C2 via 'associate': the semantic variant must rank C1 and drop C2."""
    from mr import db
    from mr import graph as G
    from mr.methods import REGISTRY

    monkeypatch.setattr(pb, "GLOBAL_DB", tmp_path / "g.sqlite")
    gz = tmp_path / "rel.gz"
    with gzip.open(gz, "wt") as f:
        for pmid in (10, 11):
            f.write(f"{pmid}\tassociate\tDisease|MESH:DS\tDisease|MESH:DA\n")   # sister S linked to A? no: A's own literature has X
            f.write(f"{pmid}\tassociate\tChemical|MESH:DX\tDisease|MESH:DA\n")
        f.write("20\ttreat\tChemical|MESH:DX\tDisease|MESH:DC1\n")
        f.write("21\ttreat\tChemical|MESH:DX\tDisease|MESH:DC1\n")
        f.write("22\tassociate\tChemical|MESH:DX\tDisease|MESH:DC2\n")
        f.write("23\tassociate\tChemical|MESH:DX\tDisease|MESH:DC2\n")
    g = pb.connect()
    pb.load_relations(g, gz)
    g.executemany("INSERT INTO pmid_dates VALUES (?,?,1)", [(10, "2019-01-01"), (11, "2019-02-01"), (20, "2019-03-01"), (21, "2019-04-01"), (22, "2019-03-01"), (23, "2019-04-01")])
    g.commit()
    pb.build_dated(g)
    con = db.connect(tmp_path / "m.sqlite")
    db.init(con)
    con.execute("UPDATE conditions SET mesh_id='DA', min_date=NULL WHERE key='pasc'")
    plain = {r for r, _ in REGISTRY["abc_transfer_global"](con, set(), "2020-01-01", "mechanism", condition_key="pasc")}
    sem = {r for r, _ in REGISTRY["abc_sem_transfer_global"](con, set(), "2020-01-01", "mechanism", condition_key="pasc")}
    assert {"ncbi_mesh:DC1", "ncbi_mesh:DC2"} <= plain
    assert "ncbi_mesh:DC1" in sem and "ncbi_mesh:DC2" not in sem


def test_treat_transfer_prefers_mechanism_matched_sister_drug(tmp_path, monkeypatch):
    """Two drugs treat sister condition S. Only D1 also acts on gene X that A's literature implicates."""
    from mr import db
    from mr.methods import REGISTRY
    from mr.methods import graph_methods as gm

    monkeypatch.setattr(pb, "GLOBAL_DB", tmp_path / "g.sqlite")
    monkeypatch.setitem(gm.SISTERS, "pasc", ["mecfs"])
    gz = tmp_path / "rel.gz"
    with gzip.open(gz, "wt") as f:
        for pmid in (10, 11):
            f.write(f"{pmid}\tassociate\tGene|100\tDisease|MESH:DA\n")        # A implicates gene X
        for pmid in (20, 21, 22):
            f.write(f"{pmid}\ttreat\tChemical|MESH:D1\tDisease|MESH:DS\n")    # D1 treats sister
            f.write(f"{pmid}\ttreat\tChemical|MESH:D2\tDisease|MESH:DS\n")    # D2 treats sister
        f.write("30\tinhibit\tChemical|MESH:D1\tGene|100\n")                  # D1 acts on X
        f.write("31\tinhibit\tChemical|MESH:D1\tGene|100\n")
    g = pb.connect()
    pb.load_relations(g, gz)
    g.executemany("INSERT INTO pmid_dates VALUES (?,?,1)", [(p, "2019-01-01") for p in (10, 11, 20, 21, 22, 30, 31)])
    g.commit()
    pb.build_dated(g)
    con = db.connect(tmp_path / "m.sqlite")
    db.init(con)
    con.execute("UPDATE conditions SET mesh_id='DA', min_date=NULL WHERE key='pasc'")
    con.execute("UPDATE conditions SET mesh_id='DS' WHERE key='mecfs'")
    ranked = REGISTRY["treat_transfer_global"](con, set(), "2020-01-01", "treatment", condition_key="pasc")
    assert [r for r, _ in ranked] == ["ncbi_mesh:D1", "ncbi_mesh:D2"]
    assert ranked[0][1] > ranked[1][1]
