from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.core import deps
from app.models.user import User
from app.services.ai_agent import process_query

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@router.post("/query", response_model=ChatResponse)
async def chat_query(
    request: ChatRequest,
    current_user: User = Depends(deps.get_current_user),
):
    """
    Process a natural language query via the AI Agent.
    """
    try:
        # Add context about the user if needed, or just pass the message
        # We could append "Responder en español" if not already implicit
        full_query = f"{request.message}. Responde siempre en español."
        response_text = await process_query(full_query)
        return ChatResponse(response=response_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
