from fastapi import FastAPI
from app.schemas import ChatRequest, ChatResponse
from app.config import APP_NAME, VERSION, DISCLAIMER
from app.utils import normalize_symptoms, generate_session_id
from app.triage import check_emergency
from app.symptom_mapper import map_symptoms
from app.llm_engine import generate_advice
from app.session_manager import store_message

app = FastAPI(title=APP_NAME, version=VERSION)

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    session_id = request.session_id or generate_session_id()
    symptoms = normalize_symptoms(request.symptoms)

    emergency, flag = check_emergency(symptoms)
    if emergency:
        response = ChatResponse(
            session_id=session_id,
            emergency=True,
            possible_conditions={},
            advice=f"🚨 Emergency symptom detected: {flag}. Seek immediate medical help.",
            disclaimer=DISCLAIMER
        )
        store_message(session_id, symptoms, response.dict())
        return response

    condition_map = map_symptoms(symptoms)
    advice = generate_advice(condition_map)

    response = ChatResponse(
        session_id=session_id,
        emergency=False,
        possible_conditions=condition_map,
        advice=advice,
        disclaimer=DISCLAIMER
    )

    store_message(session_id, symptoms, response.dict())
    return response
