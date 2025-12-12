# enricher.py
# Enrich leads with company heuristics and email guesses (offline-friendly)

import csv
from utils.company_data import detect_company_funding, detect_tech_stack
from utils.email_guess import guess_emails
import pandas as pd

def enrich_leads(leads):
    enriched = []
    for person in leads:
        company = person.get("company", "")
        funding = detect_company_funding(company)
        tech = detect_tech_stack(company)
        # attempt to form a domain guess
        domain = company.replace(" ", "").lower() + ".com" if company else None
        emails = guess_emails(person.get("name",""), company, domain=domain, limit=5)
        enriched.append({
            **person,
            "funding_stage": funding,
            "tech_stack": tech,
            "email_guesses": ";".join(emails)
        })
    return enriched

if __name__ == "__main__":
    df = pd.read_csv("sample_data.csv")
    leads = df.to_dict(orient='records')
    enriched = enrich_leads(leads)
    import pprint
    pprint.pprint(enriched[:3])
