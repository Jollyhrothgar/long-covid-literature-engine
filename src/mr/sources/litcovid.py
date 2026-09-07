"""LitCovid Long COVID collection: weekly release TSV of scored PMIDs (public domain)."""

import csv
import io
import re

from mr import config, db, http
from mr.sources import epmc


def latest_release() -> str:
    r = http.get(config.LITCOVID_FTP)
    r.raise_for_status()
    names = sorted(set(re.findall(r"release_(\d{4}W\d{2})\.tsv", r.text)))
    if not names:
        raise RuntimeError("no LitCovid release files found")
    return names[-1]


def relevant_pmids(release: str | None = None) -> tuple[str, dict[str, str]]:
    """Return (release, {pmid: 'Relevant'|'Uncertain'}) for rows not classified Irrelevant."""
    release = release or latest_release()
    r = http.get(f"{config.LITCOVID_FTP}release_{release}.tsv")
    r.raise_for_status()
    out = {}
    for row in csv.reader(io.StringIO(r.text), delimiter="\t"):
        if len(row) < 5 or row[0] == "PMID":
            continue
        pmid, manual, cls = row[0], row[1], row[4]
        if cls == "Relevant" or manual == "Relevant":
            out[pmid] = "Relevant"
        elif cls == "Uncertain":
            out[pmid] = "Uncertain"
    return release, out


def ingest(con, release: str | None = None, fetch_missing: bool = True, progress=None) -> dict:
    release, pm = relevant_pmids(release)
    run = db.start_run(con, "litcovid", release)
    known = {row["pmid"]: row["id"] for row in con.execute("SELECT id, pmid FROM papers WHERE pmid IS NOT NULL")}
    tagged = 0
    missing = []
    for pmid, cls in pm.items():
        if pmid in known:
            con.execute("INSERT OR IGNORE INTO paper_conditions VALUES (?,?,?)", (known[pmid], "pasc", f"litcovid_{cls.lower()}"))
            tagged += 1
        else:
            missing.append(pmid)
    con.commit()
    fetched = 0
    if fetch_missing and missing:
        for i in range(0, len(missing), 500):
            chunk = missing[i : i + 500]
            seen, _ = epmc.fetch_by_ids(con, [("MED", x) for x in chunk], "pasc", "litcovid_relevant")
            fetched += seen
            if progress:
                progress(i + len(chunk), len(missing))
    db.finish_run(con, run, len(pm), fetched, f"tagged_existing={tagged} missing={len(missing)}")
    return {"release": release, "relevant": len(pm), "tagged_existing": tagged, "fetched": fetched}
