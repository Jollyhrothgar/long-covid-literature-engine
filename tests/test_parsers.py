import csv
import io
import json
from pathlib import Path

import pytest

from mr import db
from mr.sources import epmc, pubtator

FX = Path(__file__).parent / "fixtures"


@pytest.fixture
def con(tmp_path):
    c = db.connect(tmp_path / "t.sqlite")
    db.init(c)
    return c


def test_epmc_to_paper_article_and_preprint():
    results = json.load(open(FX / "epmc_search.json"))["resultList"]["result"]
    papers = [epmc.to_paper(r) for r in results]
    assert all(p["epmc_id"].split(":")[0] in ("MED", "PPR", "PMC") for p in papers)
    assert all(p["pub_date"] and len(p["pub_date"]) == 10 for p in papers)
    med = [p for p in papers if p["epmc_id"].startswith("MED:")]
    ppr = [p for p in papers if p["epmc_id"].startswith("PPR:")]
    assert med and med[0]["pmid"] and not med[0]["is_preprint"]
    if ppr:
        assert ppr[0]["is_preprint"] == 1 and ppr[0]["pmid"] is None and ppr[0]["doi"]


def test_upsert_paper_is_idempotent(con):
    results = json.load(open(FX / "epmc_search.json"))["resultList"]["result"]
    p = epmc.to_paper(results[0])
    pid, new = db.upsert_paper(con, p)
    pid2, new2 = db.upsert_paper(con, {**p, "cited_by_count": 999})
    assert new and not new2 and pid == pid2
    assert con.execute("SELECT cited_by_count FROM papers WHERE id=?", (pid,)).fetchone()[0] == 999


def test_pubtator_store_doc_entities_and_relations(con):
    docs = json.load(open(FX / "pubtator_batch.json"))["PubTator3"]
    total_e = total_r = 0
    for i, doc in enumerate(docs):
        pid, _ = db.upsert_paper(con, {"epmc_id": f"MED:{doc['id']}", "pmid": str(doc["id"]), "title": "t"})
        e, r = pubtator.store_doc(con, pid, doc, "pubtator")
        total_e += e
        total_r += r
    assert total_e > 0
    pasc = con.execute("SELECT id FROM entities WHERE db='ncbi_mesh' AND db_id='D000094024'").fetchone()
    assert pasc, "PASC MeSH entity should be normalised from PubTator annotations"
    n_pe = con.execute("SELECT count(*) FROM paper_entities").fetchone()[0]
    assert n_pe == total_e


def test_pubtator_entity_dedup(con):
    a = db.entity_id(con, "disease", "ncbi_mesh", "D000094024", None)
    b = db.entity_id(con, "disease", "ncbi_mesh", "D000094024", "Post-Acute COVID-19 Syndrome")
    assert a == b
    assert con.execute("SELECT name FROM entities WHERE id=?", (a,)).fetchone()[0] == "Post-Acute COVID-19 Syndrome"


def test_epmc_annotation_uri_parsing():
    assert epmc._parse_uri("https://www.ensembl.org/Homo_sapiens/Gene/Summary?db=core;g=ENSG00000121351") == ("ensembl", "ENSG00000121351")
    assert epmc._parse_uri("http://linkedlifedata.com/resource/umls-concept/C1299624") == ("umls", "C1299624")
    assert epmc._parse_uri("http://purl.obolibrary.org/obo/CHEBI_10545") == ("obo", "CHEBI_10545")
    assert epmc._parse_uri("https://www.ebi.ac.uk/ols/ontologies/efo/terms?short_form=HP_0001370") == ("ols", "HP_0001370")
    assert epmc._parse_uri("http://identifiers.org/go/GO:0006955") == ("go", "GO:0006955")
    assert epmc._parse_uri("http://identifiers.org/ncbitaxon/9606") == ("ncbi_taxonomy", "9606")


def test_litcovid_release_parsing():
    rows = list(csv.reader(open(FX / "litcovid_release_head.tsv"), delimiter="\t"))
    assert rows[0][:5] == ["PMID", "Manual annotation", "Raw prediction", "Calibrated prediction", "Classification"]
    classes = {r[4] for r in rows[1:] if len(r) > 4}
    assert classes <= {"Relevant", "Irrelevant", "Uncertain"}


def test_epmc_to_paper_keeps_mesh_and_chemicals():
    r = {"source": "MED", "id": "1", "pubYear": "2024", "isOpenAccess": "N",
         "meshHeadingList": {"meshHeading": [{"descriptorName": "Blood-Brain Barrier", "majorTopic_YN": "Y"}, {"descriptorName": "Humans", "majorTopic_YN": "N"}]},
         "chemicalList": {"chemical": [{"name": "Autoantibodies", "registryNumber": "0"}]}}
    p = epmc.to_paper(r)
    assert json.loads(p["mesh_headings"]) == [["Blood-Brain Barrier", 1], ["Humans", 0]]
    assert json.loads(p["chemicals"]) == [["Autoantibodies", "0"]]


def test_mesh_xml_parse_and_link(con, tmp_path):
    from mr.sources import mesh
    xml = """<?xml version="1.0"?>
<DescriptorRecordSet>
<DescriptorRecord><DescriptorUI>D001812</DescriptorUI><DescriptorName><String>Blood-Brain Barrier</String></DescriptorName>
<TreeNumberList><TreeNumber>A08.186.211.180</TreeNumber><TreeNumber>G07.203.300</TreeNumber></TreeNumberList>
<ConceptList><Concept><TermList><Term><String>Blood-Brain Barrier</String></Term><Term><String>Barrier, Blood-Brain</String></Term></TermList></Concept></ConceptList>
</DescriptorRecord>
<DescriptorRecord><DescriptorUI>D000094024</DescriptorUI><DescriptorName><String>Post-Acute COVID-19 Syndrome</String></DescriptorName>
<TreeNumberList><TreeNumber>C01.748.214.500</TreeNumber></TreeNumberList>
</DescriptorRecord>
<DescriptorRecord><DescriptorUI>D009271</DescriptorUI><DescriptorName><String>Naltrexone</String></DescriptorName>
<TreeNumberList><TreeNumber>D03.132.577</TreeNumber></TreeNumberList>
<PharmacologicalActionList><PharmacologicalAction><DescriptorReferredTo><DescriptorName><String>Narcotic Antagonists</String></DescriptorName></DescriptorReferredTo></PharmacologicalAction></PharmacologicalActionList>
</DescriptorRecord>
</DescriptorRecordSet>"""
    xp = tmp_path / "desc.xml"
    xp.write_text(xml)
    recs = list(mesh.parse_xml(xp))
    assert [r["UI"] for r in recs] == ["D001812", "D000094024", "D009271"]
    assert recs[0]["ENTRY"] == ["Barrier, Blood-Brain"]
    assert recs[2]["PA"] == ["Narcotic Antagonists"] and recs[0]["PA"] == []
    for r in recs[:2]:
        con.execute("INSERT INTO mesh_descriptors (ui, name, tree_numbers, entry_terms) VALUES (?,?,?,?)", (r["UI"], r["MH"], json.dumps(r["MN"]), None))
    pid, _ = db.upsert_paper(con, {"epmc_id": "MED:1", "mesh_headings": json.dumps([["Blood-Brain Barrier", 1], ["Post-Acute COVID-19 Syndrome", 0], ["Unknown Heading", 0]])})
    assert mesh.link_headings(con) == 1
    rows = con.execute("SELECT e.type, e.db_id, pe.n_mentions FROM paper_entities pe JOIN entities e ON e.id=pe.entity_id WHERE pe.source='mesh' ORDER BY e.db_id").fetchall()
    assert [tuple(r) for r in rows] == [("disease", "D000094024", 1), ("anatomy", "D001812", 2)]
