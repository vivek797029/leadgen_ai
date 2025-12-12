# dashboard.py - Streamlit UI for LeadGenAI
import streamlit as st
import pandas as pd
from identifier import identify_targets
from enricher import enrich_leads
from ranker import rank_leads

st.set_page_config(page_title="LeadGenAI", layout="wide")
st.title("LeadGenAI — Offline-first Lead Discovery & Scoring")

col1, col2 = st.columns([1,3])

with col1:
    st.header("Controls")
    if st.button("Load Sample Leads"):
        leads = identify_targets()
        st.session_state["leads"] = leads
        st.success(f"Loaded {len(leads)} sample leads.")
    if st.button("Generate & Enrich"):
        leads = identify_targets()
        enriched = enrich_leads(leads)
        ranked = rank_leads(enriched)
        st.session_state["ranked"] = ranked
        st.success(f"Generated and ranked {len(ranked)} leads.")

    st.write("Settings")
    download_name = st.text_input("CSV filename", value="leadgen_ranked.csv")

with col2:
    st.header("Leads")
    if "ranked" in st.session_state:
        df = pd.DataFrame(st.session_state["ranked"])
        st.dataframe(df)
        st.download_button("Download CSV", df.to_csv(index=False), file_name=download_name)
    elif "leads" in st.session_state:
        df = pd.DataFrame(st.session_state["leads"])
        st.dataframe(df)
    else:
        st.info("Click 'Load Sample Leads' to begin.")

st.markdown("---")
st.markdown("**Notes:** This app uses offline sample data by default. Set `config.USE_ONLINE = True` to enable optional live queries (network required).")
