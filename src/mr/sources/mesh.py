"""MeSH descriptors (public domain): name -> UI, tree numbers, entry terms.

Source: NLM ASCII MeSH, https://nlmpubs.nlm.nih.gov/projects/mesh/MESH_FILES/asciimesh/dYYYY.bin
"""

import json
from datetime import date

from mr import config, db, http

ASCII_URL = "https://nlmpubs.nlm.nih.gov/projects/mesh/MESH_FILES/asciimesh/d{year}.bin"


def parse_ascii(text: str):
    rec: dict = {}
    for line in text.splitlines():
        if line.startswith("*NEWRECORD"):
            if rec.get("UI"):
                yield rec
            rec = {"MN": [], "ENTRY": []}
            continue
        if " = " not in line:
            continue
        k, v = line.split(" = ", 1)
        if k == "MH":
            rec["MH"] = v
        elif k == "UI":
            rec["UI"] = v
        elif k == "MN":
            rec["MN"].append(v)
        elif k in ("ENTRY", "PRINT ENTRY"):
            rec["ENTRY"].append(v.split("|")[0])
    if rec.get("UI"):
        yield rec


def ingest(con, year: int | None = None) -> int:
    year = year or date.today().year
    cache = config.CACHE_DIR / f"d{year}.bin"
    if not cache.exists():
        r = http.get(ASCII_URL.format(year=year))
        if r.status_code == 404 and year == date.today().year:
            r = http.get(ASCII_URL.format(year=year - 1))
        r.raise_for_status()
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_bytes(r.content)
    n = 0
    for rec in parse_ascii(cache.read_text(encoding="utf-8", errors="replace")):
        con.execute(
            "INSERT OR REPLACE INTO mesh_descriptors VALUES (?,?,?,?)",
            (rec["UI"], rec["MH"], json.dumps(rec["MN"]), json.dumps(rec["ENTRY"]) if rec["ENTRY"] else None),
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
