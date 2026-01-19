import json
from pathlib import Path

DATA_PATH = Path(__file__).parent.parent / "data" / "symptoms_conditions.json"

def map_symptoms(symptoms):
    with open(DATA_PATH) as f:
        database = json.load(f)

    results = {}

    for symptom in symptoms:
        if symptom in database:
            entry = database[symptom]
            category = entry["category"]
            if category not in results:
                results[category] = set()
            results[category].update(entry["conditions"])

    return {k: list(v) for k, v in results.items()}
