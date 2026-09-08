"""MeSH descriptors (public domain): name -> UI, tree numbers, entry terms.

Source: NLM XML MeSH, https://nlmpubs.nlm.nih.gov/projects/mesh/MESH_FILES/xmlmesh/descYYYY.xml
(the ASCII .bin files were withdrawn in 2026).
"""

import json
from datetime import date

from lxml import etree

from mr import config, db, http

XML_URL = "https://nlmpubs.nlm.nih.gov/projects/mesh/MESH_FILES/xmlmesh/desc{year}.xml"


def parse_xml(path):
    """Stream DescriptorRecords: {UI, MH, MN: [tree numbers], ENTRY: [entry terms]}."""
    for _, el in etree.iterparse(str(path), tag="DescriptorRecord"):
        ui = el.findtext("DescriptorUI")
        name = el.findtext("DescriptorName/String")
        trees = [t.text for t in el.findall("TreeNumberList/TreeNumber") if t.text]
        entries = []
        for term in el.findall("ConceptList/Concept/TermList/Term/String"):
            if term.text and term.text != name:
                entries.append(term.text)
        pa = [x.text for x in el.findall("PharmacologicalActionList/PharmacologicalAction/DescriptorReferredTo/DescriptorName/String") if x.text]
        el.clear()
        while el.getprevious() is not None:
            del el.getparent()[0]
        if ui and name:
            yield {"UI": ui, "MH": name, "MN": trees, "ENTRY": entries, "PA": pa}


def ingest(con, year: int | None = None) -> int:
    year = year or date.today().year
    cache = config.CACHE_DIR / f"desc{year}.xml"
    if not cache.exists() or cache.stat().st_size < 1_000_000:
        r = http.get(XML_URL.format(year=year))
        if (r.status_code != 200 or not r.content.lstrip().startswith(b"<?xml")) and year == date.today().year:
            r = http.get(XML_URL.format(year=year - 1))
        r.raise_for_status()
        if not r.content.lstrip().startswith(b"<?xml"):
            raise RuntimeError(f"unexpected content from {r.url}")
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_bytes(r.content)
    n = 0
    have = {r[1] for r in con.execute("PRAGMA table_info(mesh_descriptors)")}
    if "pharm_actions" not in have:
        con.execute("ALTER TABLE mesh_descriptors ADD COLUMN pharm_actions TEXT")
    for rec in parse_xml(cache):
        con.execute(
            "INSERT OR REPLACE INTO mesh_descriptors (ui, name, tree_numbers, entry_terms, pharm_actions) VALUES (?,?,?,?,?)",
            (rec["UI"], rec["MH"], json.dumps(rec["MN"]), json.dumps(rec["ENTRY"]) if rec["ENTRY"] else None,
             json.dumps(rec["PA"]) if rec.get("PA") else None),
        )
        n += 1
    con.commit()
    return n


def link_headings(con, limit: int | None = None) -> int:
    """Materialise papers.mesh_headings into paper_entities (source='mesh') using mesh_descriptors."""
    names = {r["name"]: r["ui"] for r in con.execute("SELECT name, ui FROM mesh_descriptors")}
    if not names:
        raise RuntimeError("run `mr ingest mesh` first")
    sql = """SELECT p.id, p.mesh_headings FROM papers p
             WHERE p.mesh_headings IS NOT NULL
               AND NOT EXISTS (SELECT 1 FROM paper_entities pe WHERE pe.paper_id=p.id AND pe.source='mesh')"""
    if limit:
        sql += f" LIMIT {int(limit)}"
    rows = con.execute(sql).fetchall()
    eid_cache: dict[str, int] = {}
    n = 0
    for pid, mh in rows:
        for name, major in json.loads(mh):
            ui = names.get(name)
            if not ui:
                continue
            eid = eid_cache.get(ui)
            if eid is None:
                eid = eid_cache[ui] = db.entity_id(con, _type_for(ui, con), "ncbi_mesh", ui, name)
            con.execute("INSERT OR REPLACE INTO paper_entities VALUES (?,?,?,?)", (pid, eid, "mesh", 2 if major else 1))
        n += 1
        if n % 5000 == 0:
            con.commit()
    con.commit()
    return n


_TREE_TYPE = {"C": "disease", "F03": "disease", "D": "chemical", "B": "species", "G": "phenomenon", "A": "anatomy", "E": "method", "F": "psychology"}
_type_cache: dict[str, str] = {}


def _type_for(ui: str, con) -> str:
    """Entity type from the MeSH tree so MeSH-derived entities line up with PubTator's (disease/chemical/species)."""
    if ui in _type_cache:
        return _type_cache[ui]
    row = con.execute("SELECT tree_numbers FROM mesh_descriptors WHERE ui=?", (ui,)).fetchone()
    t = "mesh"
    if row and row[0]:
        trees = json.loads(row[0])
        for tn in trees:
            if tn.startswith("F03"):
                t = "disease"
                break
            head = tn[0]
            if head in _TREE_TYPE:
                t = _TREE_TYPE[head]
                break
    _type_cache[ui] = t
    return t
