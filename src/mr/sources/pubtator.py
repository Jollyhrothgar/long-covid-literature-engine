"""PubTator3: normalized entities and extracted relations per paper (abstract or full text)."""

import json

from mr import config, db, http

BIOTYPE_MAP = {
    "disease": "disease", "gene": "gene", "chemical": "chemical", "species": "species",
    "variant": "variant", "cellline": "cellline", "dnamutation": "variant", "proteinmutation": "variant",
}


def _entity_from_infons(con, inf: dict) -> int | None:
    ident = inf.get("identifier") or inf.get("normalized_id")
    if not ident or ident in ("-", "None"):
        return None
    etype = BIOTYPE_MAP.get((inf.get("biotype") or inf.get("type") or "").lower(), (inf.get("type") or "other").lower())
    dbn = inf.get("database")
    dbid = inf.get("normalized_id") or ident
    if not dbn:
        if str(ident).startswith("MESH:"):
            dbn, dbid = "ncbi_mesh", ident.split(":", 1)[1]
        elif etype == "gene":
            dbn = "ncbi_gene"
        elif etype == "species":
            dbn = "ncbi_taxonomy"
        else:
            dbn = "pubtator"
    name = inf.get("name")
    if etype == "species" and (not name or name == str(dbid)):
        name = {"9606": "Homo sapiens", "10090": "Mus musculus", "10116": "Rattus norvegicus"}.get(str(dbid), name)
    return db.entity_id(con, etype, dbn, str(dbid), name)


def store_doc(con, paper_id: int, doc: dict, source: str) -> tuple[int, int]:
    counts: dict[int, int] = {}
    for p in doc.get("passages", []):
        for a in p.get("annotations", []):
            eid = _entity_from_infons(con, a.get("infons", {}))
            if eid:
                counts[eid] = counts.get(eid, 0) + 1
    for eid, n in counts.items():
        con.execute("INSERT OR REPLACE INTO paper_entities VALUES (?,?,?,?)", (paper_id, eid, source, n))
    nrel = 0
    for rel in doc.get("relations", []):
        inf = rel.get("infons", {})
        s = _entity_from_infons(con, inf.get("role1", {}))
        o = _entity_from_infons(con, inf.get("role2", {}))
        if not (s and o):
            continue
        con.execute(
            "INSERT OR IGNORE INTO relations (paper_id, subject_id, predicate, object_id, source, score) VALUES (?,?,?,?,?,?)",
            (paper_id, s, (inf.get("type") or "").lower(), o, source, float(inf["score"]) if inf.get("score") else None),
        )
        nrel += 1
    return len(counts), nrel


def annotate(con, papers: list, full: bool = False) -> tuple[int, int]:
    """Annotate up to 100 papers with PMIDs. full=True asks for PMC full text where PubTator3 has it."""
    by_pmid = {str(p["pmid"]): p for p in papers if p["pmid"]}
    if not by_pmid:
        return 0, 0
    params = {"pmids": ",".join(by_pmid)}
    if full:
        params["full"] = "true"
    r = http.get(f"{config.PUBTATOR}/publications/export/biocjson", params=params)
    source = "pubtator_full" if full else "pubtator"
    if r.status_code != 200:
        for p in by_pmid.values():
            con.execute("UPDATE papers SET pubtator_status=? WHERE id=?", (f"error_{r.status_code}", p["id"]))
        return 0, 0
    payload = r.json()
    docs = payload.get("PubTator3", payload if isinstance(payload, list) else [])
    found = set()
    n_ent = n_rel = 0
    for doc in docs:
        pmid = str(doc.get("pmid") or doc.get("id"))
        p = by_pmid.get(pmid)
        if not p:
            continue
        found.add(pmid)
        is_full = any(pp.get("infons", {}).get("section_type") not in (None, "TITLE", "ABSTRACT") for pp in doc.get("passages", []))
        e, rl = store_doc(con, p["id"], doc, "pubtator_full" if is_full else "pubtator")
        n_ent += e
        n_rel += rl
        con.execute("UPDATE papers SET pubtator_status=? WHERE id=?", ("done_full" if is_full else "done", p["id"]))
    for pmid, p in by_pmid.items():
        if pmid not in found:
            con.execute("UPDATE papers SET pubtator_status='none' WHERE id=?", (p["id"],))
    return n_ent, n_rel


def aggregate_relations(entity_accession: str, rel_type: str | None = None) -> list[dict]:
    """Corpus-wide relation counts from PubTator3 (no dates; use for exploration only)."""
    params = {"e1": entity_accession}
    if rel_type:
        params["type"] = rel_type
    r = http.get(f"{config.PUBTATOR}/relations", params=params)
    r.raise_for_status()
    return r.json()
