import uuid

def generate_session_id():
    return str(uuid.uuid4())

def normalize_symptoms(symptoms):
    return [s.strip().lower() for s in symptoms if s.strip()]
