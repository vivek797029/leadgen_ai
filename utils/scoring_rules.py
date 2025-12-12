def score_title_fit(title: str) -> int:
    title = title.lower() if title else ""
    if any(x in title for x in ["toxicology", "safety", "preclinical"]):
        return 30
    if any(x in title for x in ["scientist", "investigative"]):
        return 15
    return 5

def score_company_intent(stage: str) -> int:
    if not stage:
        return 5
    stage = stage.lower()
    if "series a" in stage or "series b" in stage:
        return 20
    if "pharma" in stage or "big" in stage or "inc" in stage:
        return 10
    return 5

def score_tech_stack(stack: str) -> int:
    stack = stack.lower() if stack else ""
    if "in vitro" in stack or "invitro" in stack or "organ-on-chip" in stack:
        return 15
    if "nam" in stack or "3d" in stack:
        return 10
    return 0

def score_location(loc: str) -> int:
    hubs = ["boston", "cambridge", "bay area", "basel", "golden triangle"]
    loc = (loc or "").lower()
    return 10 if any(h in loc for h in hubs) else 5

def score_scientific_intent(recent_publications: int, keywords: str) -> int:
    if recent_publications >= 1 and keywords:
        k = keywords.lower()
        if "liver" in k or "drug-induced" in k or "hepatic" in k:
            return 40
        return 20
    return 5
