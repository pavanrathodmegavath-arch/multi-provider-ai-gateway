from typing import Literal, Optional

from pydantic import BaseModel, Field


ProviderName = Literal["groq", "gemini", "openrouter"]


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)
    provider: ProviderName
    model: str = Field(min_length=1)
    fallback: bool = True


class TokenUsage(BaseModel):
    input_tokens: Optional[int] = None
    output_tokens: Optional[int] = None


class ChatResponse(BaseModel):
    request_id: str
    provider: str
    model: str
    response: str
    latency_ms: float
    usage: Optional[TokenUsage] = None
    status: str