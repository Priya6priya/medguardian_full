Quick backend notes:
- Run `python ingest_simulated.py` to produce backend/processed_signals.json
- Start API: `uvicorn app:app --reload --port 8000`
- GET /alerts returns generated alerts
