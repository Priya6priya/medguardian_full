import json
import re
from pathlib import Path
from typing import Dict, List

# Default symptom lexicon (used as fallback if external file missing)
_DEFAULT_SYMPTOMS = [
    "fever",
    "cough",
    "headache",
    "sore throat",
    "diarrhea",
    "vomiting",
    "nausea",
    "shortness of breath",
    "breathless",
    "fatigue",
    "loss of smell",
    "anosmia",
]

# Try to load an external JSON lexicon at nlp/symptoms.json next to this file.
def _load_symptoms() -> List[str]:
    try:
        root = Path(__file__).resolve().parent
        p = root / "symptoms.json"
        if p.exists():
            with p.open("r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list) and all(isinstance(x, str) for x in data):
                return data
    except Exception:
        # Any error -> fall back to default list
        pass
    return _DEFAULT_SYMPTOMS

SYMPTOMS = _load_symptoms()

# Location patterns: look for prepositions followed by a place name.
# Match consecutive capitalized words (e.g. "New York"). Using re.IGNORECASE
# allows matching lowercase place names as well ("in paris"). This avoids
# capturing trailing words like "today".
LOC_PATTERNS = [
    r"\b(?:in|at|near)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)",
]


def _clean_location(text: str) -> str:
    """Trim whitespace and surrounding punctuation from a location string."""
    if not text:
        return text
    return text.strip().strip(" \t\n\r\f.,;:!?'\"")


def extract_symptoms_and_location(text: str, user_location: str = None) -> Dict:
    """
    Extracts a list of symptoms and a location from free text.

    Inputs:
      - text: str (raw user text). If falsy, returns empty symptoms and user_location (if provided and non-empty) or None.
      - user_location: optional str; if provided (non-empty after strip) it is used as the location.

    Output: dict with keys:
      - "symptoms": List[str] (lowercase symptom tokens, deduplicated in order found)
      - "location": Optional[str] (user_location or regex-extracted place, cleaned)

    Notes:
      - Symptom matching is whole-word, case-insensitive to avoid substring false positives.
      - Location extraction uses simple regex heuristics and is not a full geocoder.
    """
    # Guard against missing/invalid text
    if not text or not isinstance(text, str):
        loc = None
        if user_location and isinstance(user_location, str) and user_location.strip():
            loc = user_location.strip()
        return {"symptoms": [], "location": loc}

    found: List[str] = []
    seen = set()

    # Use whole-word regex matching for each symptom (case-insensitive)
    for s in SYMPTOMS:
        pattern = r"\b" + re.escape(s) + r"\b"
        if re.search(pattern, text, flags=re.IGNORECASE):
            key = s.lower()
            if key not in seen:
                seen.add(key)
                found.append(key)

    # Prefer explicit user_location if provided
    loc = None
    if user_location and isinstance(user_location, str) and user_location.strip():
        loc = user_location.strip()
    else:
        for p in LOC_PATTERNS:
            # Prefer strict (capitalized) match first so we don't capture trailing
            # lowercase words like 'today'. If that fails, fall back to
            # case-insensitive search.
            m = re.search(p, text)
            if not m:
                m = re.search(p, text, flags=re.IGNORECASE)
            if m:
                raw = m.group(1)
                loc = _clean_location(raw)
                if loc:
                    break

    return {"symptoms": found, "location": loc}
