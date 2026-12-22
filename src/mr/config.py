import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.environ.get("MR_DATA_DIR", ROOT / "data"))
DB_PATH = DATA_DIR / "mr.sqlite"
FULLTEXT_DIR = DATA_DIR / "fulltext"
CACHE_DIR = DATA_DIR / "cache"
# Europe PMC and NCBI ask API clients for a contact address. Set MR_EMAIL to send one.
CONTACT_EMAIL = os.environ.get("MR_EMAIL", "")
USER_AGENT = "mr/0.1 (long COVID discovery engine" + (f"; mailto:{CONTACT_EMAIL})" if CONTACT_EMAIL else ")")

EPMC_REST = "https://www.ebi.ac.uk/europepmc/webservices/rest"
EPMC_ANNOT = "https://www.ebi.ac.uk/europepmc/annotations_api"
PUBTATOR = "https://www.ncbi.nlm.nih.gov/research/pubtator3-api"
LITCOVID_FTP = "https://ftp.ncbi.nlm.nih.gov/pub/lu/LongCovid/"

# Minimum seconds between requests per host. Europe PMC publishes no limit;
# PubTator3 asks for about 3 requests per second.
RATE = {"www.ebi.ac.uk": 0.15, "www.ncbi.nlm.nih.gov": 0.35, "ftp.ncbi.nlm.nih.gov": 0.5}
