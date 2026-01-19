from pydantic import BaseModel
from typing import List, Dict, Optional

class ChatRequest(BaseModel):
    session_id: Optional[str]
    language: str
    symptoms: List[str]

class ChatResponse(BaseModel):
    session_id: str
    emergency: bool
    possible_conditions: Dict[str, List[str]]
    advice: str
    disclaimer: str
