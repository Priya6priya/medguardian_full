import pandas as pd, numpy as np
from datetime import datetime, timedelta

def ewma(series, span=10):
    return series.ewm(span=span, adjust=False).mean()

def compute_alerts(events_df: pd.DataFrame):
    # events_df: columns timestamp (ISO str), symptom, location, text, id
    df = events_df.copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    # bucket by day for prototype
    df["date"] = df["timestamp"].dt.floor("D")
    grouped = df.groupby(["location","symptom","date"]).size().reset_index(name="count")
    alerts = []
    for (loc, sym), g in grouped.groupby(["location","symptom"]):
        g_sorted = g.sort_values("date")
        g_sorted = g_sorted.set_index("date").asfreq("D", fill_value=0).reset_index()
        g_sorted["ewma"] = ewma(g_sorted["count"], span=3)
        # anomaly score = (latest count - ewma) / (ewma+1)
        latest = g_sorted.iloc[-1]
        score = float((latest["count"] - latest["ewma"]) / (latest["ewma"] + 1))
        if score > 0.8 and latest["count"] >= 2:
            alerts.append({
                "location": loc,
                "symptom": sym,
                "date": latest["date"].isoformat(),
                "count": int(latest["count"]),
                "score": round(score, 3)
            })
    return alerts
