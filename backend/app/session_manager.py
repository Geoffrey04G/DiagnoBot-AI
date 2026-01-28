import json
from pathlib import Path

STORAGE_PATH = Path(__file__).parent.parent / "storage" / "chat_sessions.json"

def load_sessions():
    if not STORAGE_PATH.exists():
        return {}
    with open(STORAGE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_sessions(data):
    with open(STORAGE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def get_state(session_id):
    sessions = load_sessions()
    return sessions.get(session_id, {}).get("state", {})

def save_state(session_id, state):
    sessions = load_sessions()
    sessions[session_id] = {
        "state": state
    }
    save_sessions(sessions)
