
import re
import spacy

# Load the English NLP model from spaCy
nlp = spacy.load("en_core_web_sm")

def detect_pii(text):
    """
    Detects PII in the given text using regex and spaCy NER.
    """
    pii_data = []

    # Regex patterns for common PII
    patterns = {
        "PHONE_NUMBER": r"\b\d{3}[-.]?\d{3}[-.]?\d{4}\b",
        "DATE_OF_BIRTH": r"\b\d{1,2}[-/.]\d{1,2}[-/.]\d{2,4}\b",
        "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
        "ADDRESS": r"\b\d{1,5}\s\w.\s(\b\w*\s){1,2}\w*.\b", # Basic address pattern
    }

    for pii_type, pattern in patterns.items():
        for match in re.finditer(pattern, text):
            pii_data.append({"type": pii_type, "value": match.group(0)})

    # spaCy NER for names and other entities
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ in ["PERSON", "ORG", "GPE", "DATE"]:
            # Filter out dates already caught by regex if necessary, or refine patterns
            if not any(d["value"] == ent.text for d in pii_data if d["type"] == "DATE_OF_BIRTH"):
                pii_data.append({"type": ent.label_, "value": ent.text})
        # Additional medical PII detection could be added here with custom NER models or keyword matching

    return pii_data
