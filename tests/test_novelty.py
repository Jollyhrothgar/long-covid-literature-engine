from mr import novelty as N


def test_classify():
    assert N.classify({"abstract": 0, "fulltext": 0, "mesh": 0}, None) == "novel"
    assert N.classify({"abstract": 0, "fulltext": 2, "mesh": 0}, None) == "novel"
    assert N.classify({"abstract": 0, "fulltext": 3, "mesh": 0}, 0) == "proposed"
    assert N.classify({"abstract": 1, "fulltext": 0, "mesh": 0}, 0) == "proposed"
    assert N.classify({"abstract": 4, "fulltext": 40, "mesh": 1}, None) == "established"
    assert N.classify({"abstract": 0, "fulltext": 0, "mesh": 0}, 2) == "in_trial"


def test_corpus_mentions_counts_by_source(tmp_path):
    from mr import db
    con = db.connect(tmp_path / "m.sqlite")
    db.init(con)
    e = db.entity_id(con, "chemical", "ncbi_mesh", "D1", "drug")
    for i, src in enumerate(("pubtator", "pubtator_full", "pubtator_full", "mesh")):
        pid, _ = db.upsert_paper(con, {"epmc_id": f"MED:{i}", "pub_date": "2023-01-01"})
        con.execute("INSERT INTO paper_conditions VALUES (?,?,?)", (pid, "pasc", "t"))
        con.execute("INSERT INTO paper_entities VALUES (?,?,?,?)", (pid, e, src, 1))
    pid, _ = db.upsert_paper(con, {"epmc_id": "MED:99", "pub_date": "2023-01-01"})  # not a PASC paper
    con.execute("INSERT INTO paper_entities VALUES (?,?,?,?)", (pid, e, "pubtator_full", 1))
    con.commit()
    assert N.corpus_mentions(con, "pasc", "ncbi_mesh:D1") == {"abstract": 1, "fulltext": 2, "mesh": 1}
    assert N.corpus_mentions(con, "pasc", "ncbi_mesh:NOPE") == {"abstract": 0, "fulltext": 0, "mesh": 0}
