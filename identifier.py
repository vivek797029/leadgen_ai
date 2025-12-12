# identifier.py
# Offline-first identification: loads sample_data.csv by default.
# If config.USE_ONLINE = True, attempts to use PubMed util to find recent publications.

import pandas as pd
from config import USE_ONLINE
from utils.pubmed_scraper import find_recent_publications

SAMPLE_CSV = "sample_data.csv"

def identify_targets_from_csv(path=SAMPLE_CSV):
    df = pd.read_csv(path)
    leads = df.to_dict(orient='records')
    return leads

def identify_targets_online(titles=None):
    # PLACEHOLDER: in this offline release we keep this minimal.
    # You can extend this to do web queries, Google searches, or use authenticated APIs.
    return identify_targets_from_csv()

def identify_targets():
    if USE_ONLINE:
        return identify_targets_online()
    return identify_targets_from_csv()

if __name__ == "__main__":
    leads = identify_targets()
    import pprint
    pprint.pprint(leads[:5])
