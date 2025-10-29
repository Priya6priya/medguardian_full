from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json, os

app = FastAPI(title="MedGuardian Prototype API")

DATA_FILE = os.path.join(os.path.dirname(__file__), "processed_signals.json")

class Alert(BaseModel):
    location: str
    symptom: str
    score: float
    evidence: list

@app.get("/alerts")
def list_alerts():
    if not os.path.exists(DATA_FILE):
        return {"alerts": []}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return {"alerts": data.get("alerts", [])}

@app.post("/alerts/ack/{index}")
def ack_alert(index: int):
    if not os.path.exists(DATA_FILE):
        raise HTTPException(status_code=404, detail="No alerts data")
    with open(DATA_FILE, "r", encoding='utf-8') as f:
        data = json.load(f)
    try:
        alert = data["alerts"][index]
        alert["ack"] = True
        with open(DATA_FILE, "w", encoding='utf-8') as out:
            json.dump(data, out, indent=2)
        return {"status":"ok", "alert": alert}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
