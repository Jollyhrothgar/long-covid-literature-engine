import gzip
import sqlite3

import numpy as np

from mr import config, db, index


def _corpus(tmp_path):
    corpus = tmp_path / "mr.sqlite"
    con = sqlite3.connect(corpus)
    con.executescript(db.SCHEMA)
    con.execute("INSERT INTO conditions(key, name, tier) VALUES ('pasc','PASC',1), ('mecfs','ME/CFS',1)")
    papers = [
        (1, "MED:1", "1", "PMC1", "Microclots in long COVID plasma", "Fibrin amyloid microclots resist fibrinolysis in post-acute sequelae of COVID-19.", "2021-08-23", 0),
        (2, "MED:2", "2", None, "Orthostatic intolerance in ME/CFS", "Postural tachycardia is common in myalgic encephalomyelitis.", "2019-01-01", 0),
        (3, "PPR:3", None, None, "Ivabradine for POTS after COVID", "A preprint on heart rate lowering in post-COVID postural tachycardia.", "2022-05-01", 1),
    ]
    con.executemany("INSERT INTO papers(id, epmc_id, pmid, pmcid, title, abstract, pub_date, is_preprint, fulltext_status) VALUES (?,?,?,?,?,?,?,?,'done')", papers)
    con.executemany("INSERT INTO paper_conditions(paper_id, condition_key, source) VALUES (?,?,'test')", [(1, "pasc"), (2, "mecfs"), (3, "pasc")])
    ft = tmp_path / "fulltext" / "PMC" / "PMC1.xml.gz"
    ft.parent.mkdir(parents=True)
    with gzip.open(ft, "wb") as f:
        f.write(b"<article><body><sec><title>Results</title><p>Microclots were resistant to trypsinisation and contained alpha-2-antiplasmin. "
                b"Platelet hyperactivation was also seen in the plasma of patients.</p></sec>"
                b"<sec><title>References</title><p>Ref junk</p></sec></body></article>")
    con.execute("INSERT INTO fulltext VALUES (1, 'jats_xml', 'fulltext/PMC/PMC1.xml.gz', 1, '')")
    con.commit()
    con.close()
    return corpus


class FakeEmbedder:
    name = "fake"

    def _v(self, s):
        v = np.zeros(index.EMBED_DIM, dtype=np.float32)
        for w in s.lower().split():
            v[hash(w) % index.EMBED_DIM] += 1
        return v / (np.linalg.norm(v) or 1)

    def docs(self, texts, batch_size=32):
        return np.stack([self._v(t) for t in texts])

    def query(self, q):
        return self._v(q)


def test_build_embed_search(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    corpus = _corpus(tmp_path)
    con = index.connect(tmp_path / "index.sqlite", corpus)
    st = index.build(con, tier=1)
    assert st["abstract"] == 3 and st["body"] == 1 and st["body_chunks"] == 1
    assert index.build(con, tier=1)["abstract"] == 0  # idempotent
    assert "Ref junk" not in " ".join(r[0] for r in con.execute("SELECT text FROM chunks"))

    hits = index.search(con, "microclots resistant to fibrinolysis", k=5, dense=False)
    assert hits and hits[0].paper_id == 1 and hits[0].meta["pmid"] == "1"
    assert all(h.dense_rank is None for h in hits)

    emb = FakeEmbedder()
    assert index.embed(con, emb, batch=2) == 4
    assert index.stats(con)["embedded"] == 4 and index.stats(con)["embed_model"] == "fake"
    hits = index.search(con, "alpha-2-antiplasmin microclots", k=5, embedder=emb)
    assert hits[0].paper_id == 1 and hits[0].dense_rank is not None
    # filters
    assert {h.paper_id for h in index.search(con, "postural tachycardia", k=5, embedder=emb, conditions=["mecfs"])} == {2}
    assert {h.paper_id for h in index.search(con, "postural tachycardia", k=5, embedder=emb, since="2022")} == {3}
    assert {h.paper_id for h in index.search(con, "microclots", k=5, embedder=emb, kinds=("body",))} == {1}
    md = index.to_markdown("q", index.search(con, "ivabradine", k=2, embedder=emb))
    assert "**preprint**" in md and "PPR:3" in md


def test_fts_query_drops_stopwords():
    assert index.fts_query("What is the role of fibrin in long-COVID?") == '"role" OR "fibrin" OR "long-covid"'
