import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")


def retrieve_medical_context() -> str:
    """
    Safely retrieves medical knowledge for RAG.
    Supports:
    - medical_knowledge.txt
    - symptoms_conditions.json
    NEVER crashes the backend.
    """

    context_parts = []

    try:
        # ✅ Load medical_knowledge.txt
        medical_txt = os.path.join(DATA_DIR, "medical_knowledge.txt")
        if os.path.exists(medical_txt):
            with open(medical_txt, "r", encoding="utf-8") as f:
                context_parts.append(f.read())

        # ✅ Load symptoms_conditions.json
        symptoms_json = os.path.join(DATA_DIR, "symptoms_conditions.json")
        if os.path.exists(symptoms_json):
            with open(symptoms_json, "r", encoding="utf-8") as f:
                context_parts.append(json.dumps(json.load(f), indent=2))

        if not context_parts:
            return "General medical knowledge about common symptoms."

        return "\n\n".join(context_parts)

    except Exception:
        # HARD SAFETY FALLBACK (never break API)
        return "General medical knowledge about common symptoms."
