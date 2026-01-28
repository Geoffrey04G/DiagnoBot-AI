import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def get_groq_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return None
    return Groq(api_key=api_key)


def generate_rag_response(user_message: str, retrieved_context: str, state: dict):

    """
    FINAL RESPONSE GENERATOR
    - NO follow-up questions
    - ONLY explanation + guidance
    """

    client = get_groq_client()

    # ✅ Safe fallback (NO questions)
    if client is None:
        return (
            "Based on the information you’ve shared, your symptoms appear mild and commonly occur with viral infections "
            "or temporary fatigue. Rest, hydration, and monitoring your symptoms are usually sufficient at this stage. "
            "If symptoms worsen or new severe symptoms appear, seek medical care."
        )

    prompt = f"""
You are DiagnoBot, a preliminary medical guidance assistant.

ROLE:
You provide empathetic, conversational medical guidance.
You DO NOT diagnose or prescribe medication.

CONVERSATION CONTEXT (IMPORTANT):
- Duration: {state.get("duration")}
- Severity: {state.get("severity")}
- Associated symptoms: {state.get("associated_symptoms")}

MEDICAL KNOWLEDGE:
{retrieved_context}

USER'S LATEST MESSAGE:
"{user_message}"

INSTRUCTIONS:
- Respond like a human clinician would speak
- Acknowledge the user's discomfort emotionally
- Summarize what you understand about their symptoms
- Ask 1–2 intelligent follow-up questions IF useful
- Mention red-flag symptoms clearly
- Assign a triage level (LOW / MODERATE / HIGH) descriptively
- NO diagnosis
- NO medicine names

Write naturally, not like a template.
"""


    try:
        completion = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4
        )
        return completion.choices[0].message.content.strip()

    except Exception:
        return (
            "Based on your symptoms, this appears to be a mild and common condition. "
            "Ensure adequate rest and hydration, and monitor your symptoms closely. "
            "If you experience high fever, breathing difficulty, confusion, or worsening pain, "
            "please seek medical attention immediately."
        )
