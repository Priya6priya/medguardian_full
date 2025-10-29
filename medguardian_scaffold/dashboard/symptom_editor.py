import json
from pathlib import Path
import streamlit as st

SYM_FILE = Path(__file__).resolve().parents[1] / "nlp" / "symptoms.json"

st.set_page_config(page_title="Symptom Lexicon Editor", layout="centered")
st.title("Symptom Lexicon Editor")

st.markdown("Edit the project's symptom lexicon (stored in `nlp/symptoms.json`).")

@st.cache_data
def load_symptoms():
    try:
        with SYM_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list) and all(isinstance(x, str) for x in data):
            return [x.strip() for x in data if x.strip()]
    except Exception:
        pass
    return []

def save_symptoms(items):
    try:
        with SYM_FILE.open("w", encoding="utf-8") as f:
            json.dump(items, f, indent=2, ensure_ascii=False)
        st.success(f"Saved {len(items)} symptoms")
    except Exception as e:
        st.error(f"Failed to save: {e}")

symptoms = load_symptoms()

col1, col2 = st.columns([3,1])
with col1:
    st.subheader("Current symptoms")
    if symptoms:
        for i, s in enumerate(symptoms, 1):
            st.write(f"{i}. {s}")
    else:
        st.info("No symptoms found. You can reset to defaults below.")

with col2:
    st.subheader("Actions")
    new = st.text_input("New symptom", key="new_symptom")
    if st.button("Add"):
        if new and new.strip():
            if new.strip() in symptoms:
                st.warning("Symptom already exists")
            else:
                symptoms.append(new.strip())
                save_symptoms(symptoms)
                st.experimental_rerun()
    remove = st.selectbox("Remove symptom", [""] + symptoms)
    if st.button("Remove"):
        if remove and remove in symptoms:
            symptoms = [x for x in symptoms if x != remove]
            save_symptoms(symptoms)
            st.experimental_rerun()

if st.button("Validate"):
    if not symptoms:
        st.error("No symptoms loaded or file invalid.")
    else:
        dup = set(x for x in symptoms if symptoms.count(x) > 1)
        if dup:
            st.error(f"Duplicate entries: {', '.join(sorted(dup))}")
        else:
            st.success(f"OK — {len(symptoms)} entries")

if st.button("Reset to defaults"):
    from nlp.manage_symptoms import DEFAULT_SYMPTOMS
    save_symptoms(DEFAULT_SYMPTOMS.copy())
    st.experimental_rerun()

st.write("\n---\nMade for the MedGuardian scaffold — edits persist to nl p/symptoms.json")
