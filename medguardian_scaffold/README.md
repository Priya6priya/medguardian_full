# MedGuardian — AI-Powered Disease Outbreak Predictor (Prototype Scaffold)

This repository is a **prototype scaffold** for *MedGuardian* — an AI-powered system that ingests social media & news signals, extracts health mentions, runs anomaly detection, and surfaces alerts in a Streamlit dashboard and FastAPI backend.

> This scaffold is intended as a starting point. It uses simulated ingestion and simple rule-based NLP to demonstrate the full pipeline. Replace connectors and models with production-grade components as described in the project blueprint.

## Contents
- `backend/` — FastAPI app and API endpoints (prototype).
- `nlp/` — simple NLP scripts (symptom lexicon + basic classifiers).
- `anomaly/` — anomaly detection utilities (EWMA-based).
- `dashboard/` — Streamlit prototype for visualizing signals & alerts.
- `sample_data/` — small synthetic dataset of social posts for demo.
- `Dockerfile`, `docker-compose.yml`, `requirements.txt`.

## How to run (quick prototype)
1. Create a Python 3.10+ virtualenv and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Run the simulated ingestion to generate processed signals:
   ```bash
   python backend/ingest_simulated.py
   ```
   This reads `sample_data/social_posts.csv`, applies simple NLP, stores `processed_signals.json`.
3. Run the Streamlit dashboard:
   ```bash
   streamlit run dashboard/dashboard.py
   ```
4. Optionally run the FastAPI backend (serves alerts):
   ```bash
   uvicorn backend.app:app --reload --port 8000
   ```

## Files to upgrade for production
- Replace `backend/ingest_simulated.py` with real connectors (Twitter API/GDELT/NewsAPI/Reddit).
- Replace `nlp/rules.py` with trained HuggingFace models (multilingual), and add geolocation disambiguation.
- Replace `anomaly/ewma.py` with robust anomaly detectors (Prophet, TFT, or ensemble).

## License
MIT - Educational prototype.


## Upgrades added
- Connectors templates for Twitter and GDELT (placeholders, need API keys).
- Hugging Face fine-tuning script (nlp/train_finetune.py) and a small sample dataset.
- Prophet anomaly detector template and TFT placeholder.
- Unit tests for connectors, NLP rules, and anomaly module.
- GitHub Actions CI workflow to run tests.

See files in the repo for usage instructions and notes about dependencies (some components require heavy libraries).

## Editable NLP lexicon

The symptom lexicon used by the simple rule-based NLP is now editable at `nlp/symptoms.json`.

- `nlp/rules.py` will load `nlp/symptoms.json` at runtime and fall back to a built-in default list if the file is missing or invalid.
- To add or remove symptoms, edit `nlp/symptoms.json` (it's a simple JSON array of strings). Example:

```json
[
   "fever",
   "cough",
   "headache"
]
```

After editing, re-run the ingestion script to apply the updated lexicon:

```powershell
& "C:/Program Files/Python39/python.exe" backend\ingest_simulated.py
```

If you'd like, I can add a small CLI to manage this file programmatically.
I added a simple CLI at `nlp/manage_symptoms.py` to manage the lexicon (list/add/remove/validate/reset). Example:

```powershell
& "C:/Program Files/Python39/python.exe" nlp\manage_symptoms.py list
& "C:/Program Files/Python39/python.exe" nlp\manage_symptoms.py add "new symptom"
& "C:/Program Files/Python39/python.exe" nlp\manage_symptoms.py remove "sore throat"
& "C:/Program Files/Python39/python.exe" nlp\manage_symptoms.py validate
& "C:/Program Files/Python39/python.exe" nlp\manage_symptoms.py reset
```
