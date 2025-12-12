# LeadGenAI — Offline-First Lead Generation, Scoring & Dashboard

This repository is an **offline-first**, GitHub-ready project that demonstrates an end-to-end lead-generation pipeline:
- Identify (from sample data or optional web scraping)
- Enrich (company heuristics and email guessing)
- Rank (deterministic scoring rules from the internship spec)
- Dashboard (Streamlit UI + CSV export)

**Important**: This package is designed to run *without* paid API keys. The code provides:
- Offline demo using `sample_data.csv` (works out-of-the-box)
- Optional lightweight scraping modules (best-effort — scraping some sites like LinkedIn is restricted by site policies and bot protections)
- Email guessing fallback using common corporate email patterns
- Clear extension points so you can plug-in paid APIs later if required

---

## Quick start (recommended — uses offline sample data)

1. Create and activate virtualenv (optional but recommended)
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # mac/linux
   .venv\Scripts\activate       # windows
   pip install -r requirements.txt
   ```

2. Run Streamlit dashboard:
   ```bash
   streamlit run dashboard.py
   ```

3. Click "Load Sample Leads" or "Generate Leads" in the UI.

---

## Files in this ZIP
- `identifier.py` — discovery module (uses sample_data offline if web blocked)
- `enricher.py` — enrichment (email guessing, funding heuristics)
- `ranker.py` — scoring engine
- `dashboard.py` — Streamlit UI
- `utils/` — helper modules (pubmed_scraper, company heuristics, scoring rules)
- `sample_data.csv` — ready-to-run sample leads (10 rows)
- `README.md`, `requirements.txt`, `LICENSE`

---

## Notes about scraping & email discovery
- LinkedIn and many professional sites actively block automated scraping. This repo includes **best-effort** scraping utilities but defaults to `use_online = False`. Use the sample CSV to demo everything.
- If you later want to enable online scraping, edit `config.py` and set `USE_ONLINE = True` and provide a user agent in `config.py`. Even then, scraping LinkedIn likely requires a headful browser + login and is not recommended.
- Email discovery: the repo implements a **pattern-guessing** fallback (e.g., first.last@company.com) plus MX/domain checks. This avoids paid email-finder APIs.

---

## Want me to extend this?
Reply in the chat and I can:
- Add a simple ML model to learn weights from labeled examples
- Add LinkedIn + PubMed authenticated connectors if you want to supply credentials
- Deploy to Streamlit Cloud / Heroku / Vercel (instructions + Dockerfile)