from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import ChatRequest, ChatResponse
from app.triage import check_emergency
from app.symptom_mapper import map_symptoms
from app.rag_engine import generate_rag_response
from app.utils import retrieve_medical_context

app = FastAPI(title="DiagnoBot AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔹 Simple in-memory session store (MVP)
SESSION_STATE = {}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    user_text = req.message.strip()
    session_id = req.session_id or "default"

    # 1️⃣ Emergency check
    if check_emergency(user_text):
        return ChatResponse(
            reply=(
                "⚠️ I’m concerned about the symptoms you mentioned. "
                "They may require urgent medical attention. "
                "Please seek emergency care immediately."
            ),
            emergency=True
        )

    # Load previous state
    current_state = SESSION_STATE.get(session_id, {})

    # 2️⃣ Rule-based triage
    mapping = map_symptoms(user_text, current_state)
    SESSION_STATE[session_id] = mapping["state"]

    # 3️⃣ Ask follow-up questions if needed
    if not mapping["completed"]:
        return ChatResponse(
            reply=mapping["questions"][0],
            follow_up_questions=mapping["questions"]
        )

    # 4️⃣ RAG response after triage is complete
    context = retrieve_medical_context()
    rag_reply = generate_rag_response(
    user_text,
    context,
    SESSION_STATE[session_id]
)


    return ChatResponse(reply=rag_reply)
