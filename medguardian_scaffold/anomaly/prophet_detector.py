"""
Prophet-based detector template
- Uses prophet to model baseline and flag positive residuals.
- Install: pip install prophet  (the package name is 'prophet' or 'fbprophet' depending on environment)
"""
import pandas as pd
from prophet import Prophet
import json, os

def detect_with_prophet(series_df, date_col="ds", value_col="y", floor=0.8):
    # series_df: DataFrame with columns ds (datetime) and y (count)
    m = Prophet(yearly_seasonality=False, weekly_seasonality=True, daily_seasonality=False)
    m.fit(series_df)
    future = m.predict(series_df)
    series_df["yhat"] = future["yhat"].values
    series_df["resid"] = series_df[value_col] - series_df["yhat"]
    # simple rule: flag last point if resid more than frac of yhat
    last = series_df.iloc[-1]
    score = float(last["resid"] / (abs(last["yhat"]) + 1))
    return {"score": score, "last_count": int(last[value_col]), "yhat": float(last["yhat"])}

if __name__ == "__main__":
    print("Prophet detector template")
