"""
Simulated ingestion pipeline:
- Reads sample_data/social_posts.csv
- Applies simple rule-based NLP to extract symptom mentions & locations
- Aggregates hourly counts and runs EWMA-based anomaly scoring
- Writes backend/processed_signals.json with alerts
"""
import pandas as pd, json, os
from datetime import datetime
from nlp.rules import extract_symptoms_and_location
from anomaly.ewma import compute_alerts

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA = os.path.join(ROOT, "sample_data", "social_posts.csv")
OUT = os.path.join(os.path.dirname(__file__), "processed_signals.json")

def run():
    df = pd.read_csv(DATA, parse_dates=["timestamp"])
    df["symptoms_info"] = df.apply(lambda r: extract_symptoms_and_location(r["text"], r["user_location"]), axis=1)
    # explode
    rows = []
    for _, r in df.iterrows():
        info = r["symptoms_info"]
        if info and info.get("symptoms"):
            for s in info["symptoms"]:
                rows.append({
                    "timestamp": r["timestamp"].isoformat(),
                    "symptom": s,
                    "location": info.get("location","unknown"),
                    "text": r["text"],
                    "id": r["id"]
                })
    events = pd.DataFrame(rows)
    if events.empty:
        alerts = []
    else:
        alerts = compute_alerts(events)
    out = {"generated_at": datetime.utcnow().isoformat(), "alerts": alerts}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(f"Wrote {OUT} with {len(alerts)} alerts.")

if __name__ == "__main__":
    run()
