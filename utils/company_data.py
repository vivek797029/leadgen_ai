# Heuristic company data detection (offline-first)
KNOWN_FUNDED = {
    "neuropharm inc": "Series A",
    "biotechworks": "Series B",
    "oncobio": "Series A",
    "safepharm": "Series B",
    "triallabs": "Series A"
}

KNOWN_TECH = {
    "neuropharm inc": "in vitro",
    "biotechworks": "in vitro;organ-on-chip",
    "medcell ltd": "traditional",
    "livertech": "in vitro;hepatic spheroids",
    "oncobio": "organ-on-chip",
    "bioinnovate": "3D cell culture"
}

def detect_company_funding(company_name: str) -> str:
    if not company_name:
        return "Unknown"
    return KNOWN_FUNDED.get(company_name.lower(), "Unknown")

def detect_tech_stack(company_name: str) -> str:
    if not company_name:
        return "unknown"
    return KNOWN_TECH.get(company_name.lower(), "traditional")
