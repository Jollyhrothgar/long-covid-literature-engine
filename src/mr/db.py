import sqlite3
from datetime import UTC, datetime

from mr import config
from mr.conditions import CONDITIONS

SCHEMA = """
CREATE TABLE IF NOT EXISTS conditions (
  key TEXT PRIMARY KEY, name TEXT, tier INTEGER, mesh_id TEXT, pubtator_id TEXT, epmc_query TEXT, min_date TEXT);

CREATE TABLE IF NOT EXISTS papers (
  id INTEGER PRIMARY KEY,
  epmc_id TEXT UNIQUE,            -- SOURCE:ID as Europe PMC keys it, e.g. MED:35195253, PPR:PPR507012
  pmid TEXT, pmcid TEXT, doi TEXT,
  title TEXT, abstract TEXT, journal TEXT,
  pub_date TEXT, year INTEGER,    -- ISO date of first publication; preprint date for preprints
  is_preprint INTEGER DEFAULT 0, is_oa INTEGER DEFAULT 0, in_epmc INTEGER DEFAULT 0,
  has_tm_terms INTEGER DEFAULT 0, cited_by_count INTEGER, pub_types TEXT, license TEXT,
  fulltext_status TEXT, pubtator_status TEXT, epmc_annot_status TEXT,
  mesh_headings TEXT,             -- JSON [[descriptor name, major topic 0/1], ...] from PubMed indexing
  chemicals TEXT,                 -- JSON [[substance name, registry number], ...] from PubMed indexing
  keywords TEXT,                  -- JSON [author keywords]
  first_seen TEXT, updated TEXT);
CREATE INDEX IF NOT EXISTS papers_pmid ON papers(pmid);
CREATE INDEX IF NOT EXISTS papers_pmcid ON papers(pmcid);
CREATE INDEX IF NOT EXISTS papers_doi ON papers(doi);
CREATE INDEX IF NOT EXISTS papers_date ON papers(pub_date);

CREATE TABLE IF NOT EXISTS paper_conditions (
  paper_id INTEGER, condition_key TEXT, source TEXT,
  PRIMARY KEY (paper_id, condition_key, source));
CREATE INDEX IF NOT EXISTS pc_cond ON paper_conditions(condition_key);

CREATE TABLE IF NOT EXISTS entities (
  id INTEGER PRIMARY KEY,
  type TEXT,                      -- disease, gene, chemical, species, variant, cellline, go, method, accession, resource, other
  db TEXT, db_id TEXT, name TEXT,
  UNIQUE (type, db, db_id));

CREATE TABLE IF NOT EXISTS paper_entities (
  paper_id INTEGER, entity_id INTEGER, source TEXT, n_mentions INTEGER,
  PRIMARY KEY (paper_id, entity_id, source));
CREATE INDEX IF NOT EXISTS pe_entity ON paper_entities(entity_id);

CREATE TABLE IF NOT EXISTS relations (
  id INTEGER PRIMARY KEY,
  paper_id INTEGER, subject_id INTEGER, predicate TEXT, object_id INTEGER,
  source TEXT, score REAL, sentence TEXT,
  UNIQUE (paper_id, subject_id, predicate, object_id, source));
CREATE INDEX IF NOT EXISTS rel_subject ON relations(subject_id);
CREATE INDEX IF NOT EXISTS rel_object ON relations(object_id);

CREATE TABLE IF NOT EXISTS fulltext (
  paper_id INTEGER PRIMARY KEY, format TEXT, path TEXT, bytes INTEGER, fetched TEXT);

CREATE TABLE IF NOT EXISTS mesh_descriptors (
  ui TEXT PRIMARY KEY, name TEXT, tree_numbers TEXT, entry_terms TEXT, pharm_actions TEXT);
CREATE INDEX IF NOT EXISTS mesh_name ON mesh_descriptors(name);

CREATE TABLE IF NOT EXISTS ingest_runs (
  id INTEGER PRIMARY KEY, source TEXT, params TEXT, started TEXT, finished TEXT,
  n_seen INTEGER, n_new INTEGER, note TEXT);
"""


def now() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def connect(path=None) -> sqlite3.Connection:
    path = path or config.DB_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA busy_timeout=60000")
    con.execute("PRAGMA synchronous=NORMAL")
    con.execute("PRAGMA foreign_keys=ON")
    return con


MIGRATIONS = {"papers": {"mesh_headings": "TEXT", "chemicals": "TEXT", "keywords": "TEXT"}, "conditions": {"min_date": "TEXT"},
              "mesh_descriptors": {"pharm_actions": "TEXT"}}


def init(con: sqlite3.Connection) -> None:
    con.executescript(SCHEMA)
    for table, cols in MIGRATIONS.items():
        have = {r[1] for r in con.execute(f"PRAGMA table_info({table})")}
        for col, typ in cols.items():
            if col not in have:
                con.execute(f"ALTER TABLE {table} ADD COLUMN {col} {typ}")
    con.executemany(
        "INSERT OR REPLACE INTO conditions VALUES (?,?,?,?,?,?,?)",
        [(c.key, c.name, c.tier, c.mesh_id, c.pubtator_id, c.epmc_query, c.min_date) for c in CONDITIONS],
    )
    con.commit()


def upsert_paper(con: sqlite3.Connection, p: dict) -> tuple[int, bool]:
    """Insert or update by epmc_id. Returns (paper_id, is_new)."""
    row = con.execute("SELECT id FROM papers WHERE epmc_id=?", (p["epmc_id"],)).fetchone()
    ts = now()
    if row:
        cols = [k for k in p if k != "epmc_id"]
        con.execute(
            f"UPDATE papers SET {', '.join(f'{k}=?' for k in cols)}, updated=? WHERE id=?",
            [p[k] for k in cols] + [ts, row["id"]],
        )
        return row["id"], False
    cols = list(p) + ["first_seen", "updated"]
    cur = con.execute(
        f"INSERT INTO papers ({', '.join(cols)}) VALUES ({', '.join('?' * len(cols))})",
        [p[k] for k in p] + [ts, ts],
    )
    return cur.lastrowid, True


def entity_id(con: sqlite3.Connection, type_: str, db: str, db_id: str, name: str | None) -> int:
    row = con.execute("SELECT id, name FROM entities WHERE type=? AND db=? AND db_id=?", (type_, db, db_id)).fetchone()
    if row:
        if name and not row["name"]:
            con.execute("UPDATE entities SET name=? WHERE id=?", (name, row["id"]))
        return row["id"]
    return con.execute("INSERT INTO entities (type, db, db_id, name) VALUES (?,?,?,?)", (type_, db, db_id, name)).lastrowid


def start_run(con, source: str, params: str) -> int:
    return con.execute("INSERT INTO ingest_runs (source, params, started) VALUES (?,?,?)", (source, params, now())).lastrowid


def finish_run(con, run_id: int, n_seen: int, n_new: int, note: str = "") -> None:
    con.execute("UPDATE ingest_runs SET finished=?, n_seen=?, n_new=?, note=? WHERE id=?", (now(), n_seen, n_new, note, run_id))
    con.commit()


def paper_ids_for(con, condition_keys: list[str] | None, tier: int | None, where: str = "1=1", limit: int | None = None) -> list[sqlite3.Row]:
    sql = f"""SELECT DISTINCT p.* FROM papers p
              JOIN paper_conditions pc ON pc.paper_id = p.id
              JOIN conditions c ON c.key = pc.condition_key
              WHERE {where}"""
    args: list = []
    if condition_keys:
        sql += f" AND c.key IN ({','.join('?' * len(condition_keys))})"
        args += condition_keys
    if tier is not None:
        sql += " AND c.tier <= ?"
        args.append(tier)
    sql += " ORDER BY c.tier, p.pub_date DESC"
    if limit:
        sql += f" LIMIT {int(limit)}"
    return con.execute(sql, args).fetchall()
