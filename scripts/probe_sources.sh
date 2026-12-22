#!/usr/bin/env bash
# Re-run the live source probes from docs/scoping.md. No API keys needed.
set -u
# Set MR_EMAIL to identify yourself to OpenAlex (its "polite pool").
M="mailto=${MR_EMAIL:-}"
EPMC='https://www.ebi.ac.uk/europepmc/webservices/rest/search'
count() { python3 -c "import sys,json; d=json.load(sys.stdin); print($1)"; }

echo "OpenAlex long covid works:"; curl -s "https://api.openalex.org/works?search=%22long%20covid%22%20OR%20%22post-acute%20sequelae%22%20OR%20%22post-COVID%20condition%22&per-page=1&$M" | count "d['meta']['count']"
echo "Europe PMC total:";     curl -s "$EPMC?query=%28%22long%20covid%22%20OR%20%22post-acute%20sequelae%22%20OR%20%22post-COVID-19%20condition%22%20OR%20PASC%29&format=json&pageSize=1" | count "d['hitCount']"
echo "Europe PMC preprints:"; curl -s "$EPMC?query=%28%22long%20covid%22%20OR%20%22post-acute%20sequelae%22%29%20AND%20SRC:PPR&format=json&pageSize=1" | count "d['hitCount']"
echo "Europe PMC OA fulltext:"; curl -s "$EPMC?query=%28%22long%20covid%22%20OR%20%22post-acute%20sequelae%22%29%20AND%20HAS_FT:Y%20AND%20OPEN_ACCESS:Y&format=json&pageSize=1" | count "d['hitCount']"
echo "PubMed MeSH PASC:";     curl -s 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%22Post-Acute%20COVID-19%20Syndrome%22%5BMeSH%5D&retmode=json' | count "d['esearchresult']['count']"
echo "ClinicalTrials.gov:";   curl -s 'https://clinicaltrials.gov/api/v2/studies?query.cond=long%20covid&countTotal=true&pageSize=1' | count "d['totalCount']"
echo "LitCovid latest release:"; curl -s https://ftp.ncbi.nlm.nih.gov/pub/lu/LongCovid/ | grep -oE 'release_[0-9W]+\.tsv' | tail -1
