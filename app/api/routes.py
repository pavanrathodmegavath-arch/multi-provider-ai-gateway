from fastapi import APIRouter

from app.schemas import ChatRequest

router = APIRouter()


@router.post("/v1/chat/completions")
async def chat_completion(request: ChatRequest):
    return {
        "message": "Chat request received successfully!",
        "provider": request.provider,
        "model": request.model,
        "fallback_enabled": request.fallback
    }
