EMERGENCY_KEYWORDS = [
    "chest pain",
    "difficulty breathing",
    "unconscious",
    "severe bleeding",
    "stroke",
    "heart attack",
    "seizure",
    "high fever with rash"
]

def check_emergency(text: str):
    for keyword in EMERGENCY_KEYWORDS:
        if keyword in text:
            return (
                "⚠️ This may indicate a medical emergency. "
                "Please seek immediate medical attention or contact emergency services."
            )
    return None
