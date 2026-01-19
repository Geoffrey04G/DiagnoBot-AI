import json
from pathlib import Path

DATA_PATH = Path(__file__).parent.parent / "data" / "emergency_rules.json"

def check_emergency(symptoms):
    with open(DATA_PATH) as f:
        rules = json.load(f)

    for symptom in symptoms:
        if symptom in rules["red_flags"]:
            return True, symptom

    return False, None
