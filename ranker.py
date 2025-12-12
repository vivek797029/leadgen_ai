# ranker.py - uses scoring rules to assign a score 0-100
from utils.scoring_rules import (
    score_title_fit,
    score_company_intent,
    score_tech_stack,
    score_location,
    score_scientific_intent
)

def rank_leads(leads):
    ranked = []
    for p in leads:
        s = 0
        s += score_title_fit(p.get("title"))
        s += score_company_intent(p.get("funding_stage"))
        s += score_tech_stack(p.get("tech_stack"))
        s += score_location(p.get("location"))
        try:
            recent = int(p.get("recent_publications", 0))
        except Exception:
            recent = 0
        s += score_scientific_intent(recent, p.get("pubmed_keywords", ""))
        s = min(s, 100)
        p_copy = dict(p)
        p_copy["score"] = s
        ranked.append(p_copy)
    ranked = sorted(ranked, key=lambda x: x["score"], reverse=True)
    return ranked

if __name__ == "__main__":
    import pandas as pd
    df = pd.read_csv("sample_data.csv")
    from enricher import enrich_leads
    enriched = enrich_leads(df.to_dict(orient='records'))
    ranked = rank_leads(enriched)
    import pprint
    pprint.pprint(ranked[:5])
