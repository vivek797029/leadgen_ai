# Very lightweight helper to query PubMed's E-Utilities.
# NOTE: This does not require an API key and uses NCBI's open endpoints.
# Network availability is required if USE_ONLINE is True in config.py.
import requests
import xml.etree.ElementTree as ET

def find_recent_publications(author_name: str, retmax: int = 5) -> dict:
    result = {"recent": 0, "keywords": ""}
    if not author_name:
        return result
    try:
        params = {
            "db": "pubmed",
            "term": author_name,
            "retmax": retmax,
            "retmode": "xml"
        }
        r = requests.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", params=params, timeout=10)
        if r.status_code != 200:
            return result
        root = ET.fromstring(r.text)
        ids = root.findall(".//Id")
        count = len(ids)
        # For demo we consider any result as having relevant keywords 'liver' occasionally
        return {"recent": count, "keywords": "Drug-Induced Liver Injury" if count>0 else ""}
    except Exception:
        return result
