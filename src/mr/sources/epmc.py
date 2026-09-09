"""Europe PMC: search (metadata + abstracts), OA full-text XML, text-mined annotations."""

import gzip
import json
from collections.abc import Iterator
from urllib.parse import urlsplit

from mr import config, db, http

PREPRINT_SOURCES = {"PPR"}


def search(query: str, page_size: int = 1000, max_records: int | None = None) -> Iterator[dict]:
    """Yield raw Europe PMC 'core' results for a query, following cursorMark."""
    cursor = "*"
    seen = 0
    while True:
        r = http.get(
            f"{config.EPMC_REST}/search",
            params={"query": query, "format": "json", "resultType": "core", "pageSize": page_size, "cursorMark": cursor},
        )
        r.raise_for_status()
        d = r.json()
        results = d.get("resultList", {}).get("result", [])
        for x in results:
            yield x
            seen += 1
            if max_records and seen >= max_records:
                return
        nxt = d.get("nextCursorMark")
        if not results or not nxt or nxt == cursor:
            return
        cursor = nxt


def to_paper(r: dict) -> dict:
    src = r.get("source")
    pub_types = [t for t in (r.get("pubTypeList") or {}).get("pubType", [])]
    ftl = (r.get("fullTextIdList") or {}).get("fullTextId", [])
    pmcid = r.get("pmcid") or next((x for x in ftl if str(x).startswith("PMC")), None)
    mesh = [[m.get("descriptorName"), int(m.get("majorTopic_YN") == "Y")] for m in (r.get("meshHeadingList") or {}).get("meshHeading", [])]
    chems = [[c.get("name"), c.get("registryNumber")] for c in (r.get("chemicalList") or {}).get("chemical", [])]
    kws = (r.get("keywordList") or {}).get("keyword", [])
    return {
        "epmc_id": f"{src}:{r.get('id')}",
        "pmid": r.get("pmid"),
        "pmcid": pmcid,
        "doi": (r.get("doi") or "").lower() or None,
        "title": r.get("title"),
        "abstract": r.get("abstractText"),
        "journal": r.get("journalTitle") or ((r.get("journalInfo") or {}).get("journal") or {}).get("title"),
        "pub_date": r.get("firstPublicationDate"),
        "year": int(r["pubYear"]) if r.get("pubYear") else None,
        "is_preprint": int(src in PREPRINT_SOURCES or "Preprint" in pub_types),
        "is_oa": int(r.get("isOpenAccess") == "Y"),
        "in_epmc": int(r.get("inEPMC") == "Y"),
        "has_tm_terms": int(r.get("hasTextMinedTerms") == "Y"),
        "cited_by_count": r.get("citedByCount"),
        "pub_types": json.dumps(pub_types) if pub_types else None,
        "license": r.get("license"),
        "mesh_headings": json.dumps(mesh) if mesh else None,
        "chemicals": json.dumps(chems) if chems else None,
        "keywords": json.dumps(kws) if kws else None,
    }


def ingest_condition(con, condition, max_records: int | None = None, progress=None) -> tuple[int, int]:
    run = db.start_run(con, "epmc", json.dumps({"condition": condition.key, "max": max_records}))
    seen = new = 0
    for r in search(condition.epmc_query, max_records=max_records):
        pid, is_new = db.upsert_paper(con, to_paper(r))
        con.execute("INSERT OR IGNORE INTO paper_conditions VALUES (?,?,?)", (pid, condition.key, "epmc_query"))
        seen += 1
        new += is_new
        if seen % 1000 == 0:
            con.commit()
            if progress:
                progress(seen)
    db.finish_run(con, run, seen, new)
    return seen, new


def fetch_by_ids(con, ids: list[tuple[str, str]], condition_key: str, source: str) -> tuple[int, int]:
    """Fetch metadata for (SRC, EXT_ID) pairs not yet in the db, tagging them with a condition."""
    seen = new = 0
    for i in range(0, len(ids), 50):
        chunk = ids[i : i + 50]
        q = " OR ".join(f"(SRC:{s} AND EXT_ID:{x})" for s, x in chunk)
        for r in search(q, page_size=100):
            pid, is_new = db.upsert_paper(con, to_paper(r))
            con.execute("INSERT OR IGNORE INTO paper_conditions VALUES (?,?,?)", (pid, condition_key, source))
            seen += 1
            new += is_new
        con.commit()
    return seen, new


def fulltext_path(epmc_id: str):
    src, ident = epmc_id.split(":", 1)
    return config.FULLTEXT_DIR / src / f"{ident}.xml.gz"


def download_fulltext(paper) -> tuple[str, str | None, int]:
    """Fetch OA full-text XML for a paper row and write it to disk (no DB access; thread-safe).

    Returns (status, relative_path, bytes)."""
    src, ident = paper["epmc_id"].split(":", 1)
    if src == "MED" and not paper["pmcid"]:
        return "no_pmc", None, 0
    target = paper["pmcid"] if src == "MED" else ident
    r = http.get(f"{config.EPMC_REST}/{target}/fullTextXML")
    if r.status_code == 200 and (r.content.startswith(b"<?xml") or b"<article" in r.content[:500]):
        path = fulltext_path(paper["epmc_id"])
        path.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(path, "wb") as f:
            f.write(r.content)
        return "done", str(path.relative_to(config.DATA_DIR)), len(r.content)
    if r.status_code == 404:
        return "not_available", None, 0
    return f"error_{r.status_code}", None, 0


def record_fulltext(con, paper, result: tuple[str, str | None, int]) -> None:
    status, rel, nbytes = result
    if status == "done":
        con.execute("INSERT OR REPLACE INTO fulltext VALUES (?,?,?,?,?)", (paper["id"], "jats_xml", rel, nbytes, db.now()))
    con.execute("UPDATE papers SET fulltext_status=? WHERE id=?", (status, paper["id"]))


def fetch_fulltext(con, paper) -> str:
    """Download OA full-text XML for a paper row. Returns status string."""
    result = download_fulltext(paper)
    record_fulltext(con, paper, result)
    return result[0]


# --- annotations -----------------------------------------------------------

TYPE_MAP = {
    "Genes/Proteins": "gene", "Diseases": "disease", "Chemicals": "chemical", "Organisms": "species",
    "Gene Ontology": "go", "Experimental Methods": "method", "Accession Numbers": "accession",
    "Resources": "resource", "Gene Disease Relationship": "gene_disease", "Gene Mutations": "variant",
    "Clinical Drug Efficacy": "drug_efficacy", "Clinical Drug Adverse Reactions": "drug_adr",
}


def _parse_uri(uri: str) -> tuple[str, str]:
    """Map an annotation URI to (db, id)."""
    u = urlsplit(uri)
    host, path, q = u.netloc, u.path, u.query
    if host == "identifiers.org":  # e.g. /go/GO:0006955, /ncbitaxon/9606, /ena.embl/MN908947
        parts = path.strip("/").split("/", 1)
        if len(parts) == 2:
            dbn = {"ncbitaxon": "ncbi_taxonomy", "taxonomy": "ncbi_taxonomy"}.get(parts[0], parts[0])
            return dbn, parts[1]
    if "ensembl" in host:
        return "ensembl", q.split("g=")[-1]
    if "uniprot" in host:
        return "uniprot", path.rstrip("/").rsplit("/", 1)[-1]
    if "umls-concept" in path:
        return "umls", path.rsplit("/", 1)[-1]
    if "obolibrary" in host:
        return "obo", path.rsplit("/", 1)[-1]
    if "ols" in path and "short_form=" in q:
        return "ols", q.split("short_form=")[-1].split("&")[0]
    if "ncbi.nlm.nih.gov/Taxonomy" in uri or "taxonomy" in path.lower():
        return "ncbi_taxonomy", q.split("id=")[-1] if "id=" in q else path.rsplit("/", 1)[-1]
    if "geneontology" in host or "GO_" in uri:
        return "go", path.rsplit("/", 1)[-1]
    return host or "uri", (path + ("?" + q if q else "")).strip("/")[:200]


def annotate(con, papers: list) -> int:
    """Fetch Europe PMC annotations for up to 8 papers, store mention counts. Returns count annotated."""
    ids = []
    for p in papers:
        src, ident = p["epmc_id"].split(":", 1)
        ids.append(f"{src}:{ident}")
    r = http.get(f"{config.EPMC_ANNOT}/annotationsByArticleIds", params={"articleIds": ",".join(ids), "format": "JSON"})
    if r.status_code != 200:
        for p in papers:
            con.execute("UPDATE papers SET epmc_annot_status=? WHERE id=?", (f"error_{r.status_code}", p["id"]))
        return 0
    by_id = {f"{a['source']}:{a['extId']}": a for a in r.json()}
    done = 0
    for p in papers:
        a = by_id.get(p["epmc_id"])
        if not a:
            con.execute("UPDATE papers SET epmc_annot_status='none' WHERE id=?", (p["id"],))
            continue
        counts: dict[tuple, int] = {}
        for ann in a.get("annotations", []):
            etype = TYPE_MAP.get(ann.get("type"), "other")
            for tag in ann.get("tags", []):
                dbn, dbid = _parse_uri(tag.get("uri", ""))
                key = (etype, dbn, dbid, tag.get("name"))
                counts[key] = counts.get(key, 0) + 1
        for (etype, dbn, dbid, name), n in counts.items():
            eid = db.entity_id(con, etype, dbn, dbid, name)
            con.execute("INSERT OR REPLACE INTO paper_entities VALUES (?,?,?,?)", (p["id"], eid, "epmc", n))
        con.execute("UPDATE papers SET epmc_annot_status='done' WHERE id=?", (p["id"],))
        done += 1
    return done
