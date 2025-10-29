import streamlit as st, json, os, pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_FILE = os.path.join(ROOT, "backend", "processed_signals.json")
SAMPLE_POSTS = os.path.join(ROOT, "sample_data", "social_posts.csv")

st.set_page_config(page_title="MedGuardian Prototype", layout="wide")
st.title("MedGuardian — Prototype Dashboard")

col1, col2 = st.columns([1,2])

with col1:
    st.header("Alerts")
    if os.path.exists(DATA_FILE):
        data = json.load(open(DATA_FILE, "r", encoding="utf-8"))
        alerts = data.get("alerts", [])
        if alerts:
            for i,a in enumerate(alerts):
                st.markdown(f"**{i+1}. {a['symptom'].title()} — {a['location']}**")
                st.write(f"Date: {a['date']}  •  Count: {a['count']}  •  Score: {a['score']}")
                if st.button(f"Ack {i}", key=f"ack_{i}"):
                    st.experimental_rerun()
        else:
            st.info("No alerts currently.")
    else:
        st.info("Run the ingestion script to generate alerts: `python backend/ingest_simulated.py`")

with col2:
    st.header("Supporting Posts (sample)")
    if os.path.exists(SAMPLE_POSTS):
        df = pd.read_csv(SAMPLE_POSTS, parse_dates=["timestamp"])
        st.dataframe(df[["timestamp","user","user_location","text"]].tail(100))
    else:
        st.info("No sample posts available.")
