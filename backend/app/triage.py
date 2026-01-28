EMERGENCY_SYMPTOMS = [
    "chest pain",
    "difficulty breathing",
    "unconscious",
    "severe bleeding",
    "stroke",
    "heart attack",
    "seizure",
    "high fever with rash"
]

def check_emergency(text: str) -> bool:
    text = text.lower()
    return any(symptom in text for symptom in EMERGENCY_SYMPTOMS)
