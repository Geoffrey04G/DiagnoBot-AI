import json
from pathlib import Path

STORAGE_PATH = Path(__file__).parent.parent / "storage" / "chat_sessions.json"

def load_sessions():
    if not STORAGE_PATH.exists():
        return {}
    with open(STORAGE_PATH) as f:
        return json.load(f)

def save_sessions(data):
    with open(STORAGE_PATH, "w") as f:
        json.dump(data, f, indent=2)

def store_message(session_id, user_symptoms, response):
    sessions = load_sessions()

    if session_id not in sessions:
        sessions[session_id] = []

    sessions[session_id].append({
        "symptoms": user_symptoms,
        "response": response
    })

    save_sessions(sessions)
