"""Treatment gold from ClinicalTrials.gov: drugs chosen for trials in a condition, with first start date.

This is the natural target for 'missed treatments': a method should rank a drug highly before the
first trial that tests it in the condition was registered. Intervention names are mapped to MeSH
descriptor UIs through mesh_descriptors names and entry terms (local, no extra API calls).
"""

import json
import re

from mr import config, http
from mr.novelty import CT_TERMS, CT_URL

FIELDS = "NCTId,StartDate,InterventionName,InterventionType,Phase,OverallStatus,BriefTitle"


def fetch_trials(condition_key: str, max_pages: int = 20) -> list[dict]:
    cond = CT_TERMS[condition_key]
    out, token = [], None
    for _ in range(max_pages):
        params = {"query.cond": cond, "fields": FIELDS, "pageSize": 100, "countTotal": "true"}
        if token:
            params["pageToken"] = token
        r = http.get(CT_URL, params=params)
        r.raise_for_status()
        d = r.json()
        for s in d.get("studies", []):
            ps = s.get("protocolSection", {})
            ivs = ps.get("armsInterventionsModule", {}).get("interventions", [])
            out.append({
                "nct": ps.get("identificationModule", {}).get("nctId"),
                "title": ps.get("identificationModule", {}).get("briefTitle"),
                "start": (ps.get("statusModule", {}).get("startDateStruct") or {}).get("date"),
                "status": ps.get("statusModule", {}).get("overallStatus"),
                "phases": ps.get("designModule", {}).get("phases", []),
                "interventions": [(i.get("name"), i.get("type")) for i in ivs],
            })
        token = d.get("nextPageToken")
        if not token:
            break
    return out


_STRIP = re.compile(r"\b(\d+(\.\d+)?\s*(mg|mcg|µg|ug|g|ml|iu|%)(/\w+)?|tablets?|capsules?|oral|intravenous|iv|placebo|daily|dose|low[- ]dose|high[- ]dose)\b", re.I)


def normalise(name: str) -> str:
    n = _STRIP.sub(" ", name or "")
    n = re.sub(r"[\(\)\[\],;:]", " ", n)
    return re.sub(r"\s+", " ", n).strip().lower()


NOT_TREATMENTS = re.compile(r"vaccine|placebo|saline|sodium chloride|\bwater\b|solution|standard of care|usual care|sham", re.I)


def mesh_lookup(con) -> dict[str, str]:
    """lowercased name or entry term -> UI, for descriptors with a pharmacological action (real drugs, biologics,
    supplements with known activity), excluding vaccines and vehicles."""
    idx: dict[str, str] = {}
    for ui, name, trees, entries, pa in con.execute("SELECT ui, name, tree_numbers, entry_terms, pharm_actions FROM mesh_descriptors"):
        if not pa or NOT_TREATMENTS.search(name):
            continue
        idx.setdefault(name.lower(), ui)
        for e in json.loads(entries or "[]"):
            idx.setdefault(e.lower(), ui)
    return idx


def build(con, condition_key: str, first_after: str = "2020-06-01") -> tuple[list[dict], list[str]]:
    idx = mesh_lookup(con)
    trials = fetch_trials(condition_key)
    first: dict[str, dict] = {}
    unmapped: list[str] = []
    for t in trials:
        if not t["start"]:
            continue
        start = t["start"] if len(t["start"]) == 10 else t["start"] + "-01"
        for name, typ in t["interventions"]:
            if typ not in ("DRUG", "BIOLOGICAL", "DIETARY_SUPPLEMENT") or NOT_TREATMENTS.search(name or ""):
                continue
            key = normalise(name)
            ui = idx.get(key)
            if not ui:
                # try each comma/plus separated component and the first two words
                for part in re.split(r"\s*(?:\+|/| and | with )\s*", key):
                    ui = idx.get(part.strip())
                    if ui:
                        break
                if not ui:
                    words = key.split()
                    ui = idx.get(" ".join(words[:2])) or idx.get(words[0]) if words else None
            if not ui:
                unmapped.append(name)
                continue
            e = first.setdefault(ui, {"tag": f"trial_{condition_key}_{ui}", "a": condition_key, "kind": "treatment", "auto": True, "source": "clinicaltrials.gov",
                                      "targets": [f"ncbi_mesh:{ui}"], "target_names": [None], "disclosure": start, "trials": []})
            e["trials"].append({"nct": t["nct"], "start": start, "name": name, "phases": t["phases"]})
            if start < e["disclosure"]:
                e["disclosure"] = start
    names = {ui: n for ui, n in con.execute("SELECT ui, name FROM mesh_descriptors")}
    out = []
    for ui, e in first.items():
        e["target_names"] = [names.get(ui, ui)]
        e["n_trials"] = len(e["trials"])
        if e["disclosure"] >= first_after:
            out.append(e)
    out.sort(key=lambda e: (-e["n_trials"], e["disclosure"]))
    return out, unmapped
