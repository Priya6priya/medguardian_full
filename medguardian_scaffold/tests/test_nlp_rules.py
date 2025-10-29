from nlp.rules import extract_symptoms_and_location


def test_nlp_extract_user_location():
    res = extract_symptoms_and_location("I have fever and cough", "Mumbai")
    assert "fever" in res["symptoms"]
    assert "cough" in res["symptoms"]
    assert res["location"] == "Mumbai"


def test_nlp_extract_extracted_location_capitalized():
    res = extract_symptoms_and_location("Feeling unwell in New York today", None)
    assert res["location"] == "New York"


def test_nlp_extract_extracted_location_lowercase():
    res = extract_symptoms_and_location("i'm sick in paris.", None)
    assert res["location"] == "paris"


def test_symptom_detection_and_dedup():
    res = extract_symptoms_and_location("Fever fever and cough!", None)
    # deduplicated and lowercased
    assert res["symptoms"] == ["fever", "cough"]


def test_empty_text_and_no_location():
    res = extract_symptoms_and_location("", None)
    assert res["symptoms"] == []
    assert res["location"] is None
