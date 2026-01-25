from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import ChatRequest, ChatResponse
from app.triage import check_emergency
from app.symptom_mapper import analyze_symptoms

app = FastAPI(title="DiagnoBot AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    user_text = request.message.lower()

    # 1️⃣ Emergency check
    emergency = check_emergency(user_text)
    if emergency:
        return ChatResponse(
            reply=emergency,
            emergency=True
        )

    # 2️⃣ Symptom analysis (non-diagnostic)
    reply = analyze_symptoms(user_text)

    return ChatResponse(
        reply=reply,
        emergency=False
    )
