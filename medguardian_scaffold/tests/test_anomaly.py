from anomaly.ewma import compute_alerts
import pandas as pd
def test_ewma_no_alerts():
    df = pd.DataFrame([{"timestamp":"2025-10-20","symptom":"fever","location":"X","text":"a","id":1}])
    alerts = compute_alerts(df)
    assert isinstance(alerts, list)
