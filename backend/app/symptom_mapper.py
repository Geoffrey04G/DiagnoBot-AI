def map_symptoms(text: str, current_state: dict | None = None):
    text = text.lower()

    state = current_state or {
        "duration": None,
        "severity": None,
        "associated_symptoms": None
    }

    # Detect duration
    if not state["duration"] and any(word in text for word in ["day", "days", "hour", "hours"]):
        state["duration"] = text

    # Detect severity
    if not state["severity"] and any(word in text for word in ["mild", "moderate", "severe", "heavy"]):
        state["severity"] = text

    # Detect associated symptoms
    if not state["associated_symptoms"] and any(
        word in text for word in ["throat", "cough", "body pain", "fatigue"]
    ):
        state["associated_symptoms"] = text

    questions = []

    if not state["duration"]:
        questions.append("How long have you been experiencing these symptoms?")
    elif not state["severity"]:
        questions.append("How severe are the symptoms — mild, moderate, or severe?")
    elif not state["associated_symptoms"]:
        questions.append(
            "Do you have any other symptoms like sore throat, cough, body pain, or fatigue?"
        )

    return {
        "state": state,
        "questions": questions,
        "completed": len(questions) == 0
    }
