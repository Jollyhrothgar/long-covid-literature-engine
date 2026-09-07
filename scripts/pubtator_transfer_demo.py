#!/usr/bin/env python3
"""Cross-condition treatment transfer, naive version, via PubTator3 relations.

Lists chemicals with 'treat' relations to a sister condition that have no
'treat' relation to PASC in PubTator3. Demonstrates method 1 in
docs/discovery-design.md and its main failure mode: absence from PubTator3
relations is not novelty (midodrine and fludrocortisone appear here despite
being used for long COVID POTS). A real novelty check must consult full-text
co-occurrence and ClinicalTrials.gov.

No API key needed. Usage: python3 scripts/pubtator_transfer_demo.py
"""
import json
import sys
import urllib.request

BASE = "https://www.ncbi.nlm.nih.gov/research/pubtator3-api/relations"
PASC = "@DISEASE_Post_Acute_COVID_19_Syndrome"
SISTERS = {
    "ME/CFS": "@DISEASE_Fatigue_Syndrome_Chronic",
    "POTS": "@DISEASE_Postural_Orthostatic_Tachycardia_Syndrome",
    "Fibromyalgia": "@DISEASE_Fibromyalgia",
}
MIN_PAPERS = 3


def treat_chemicals(entity: str) -> dict[str, int]:
    with urllib.request.urlopen(f"{BASE}?e1={entity}&type=treat", timeout=60) as r:
        rels = json.load(r)
    return {x["source"]: x["publications"] for x in rels if x["source"].startswith("@CHEMICAL")}


def main() -> int:
    pasc = treat_chemicals(PASC)
    print(f"PASC: {len(pasc)} chemicals with a 'treat' relation in PubTator3")
    for name, ent in SISTERS.items():
        other = treat_chemicals(ent)
        cand = sorted(((k, v) for k, v in other.items() if k not in pasc and v >= MIN_PAPERS), key=lambda kv: -kv[1])
        print(f"\n{name}: {len(other)} treat chemicals; {len(cand)} with >={MIN_PAPERS} papers and no PASC treat edge")
        for k, v in cand[:25]:
            print(f"  {k.removeprefix('@CHEMICAL_'):40s} {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
