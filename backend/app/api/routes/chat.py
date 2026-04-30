from fastapi import APIRouter, HTTPException

from app.core.llm import LLMProviderError
from app.core.services import submit_chat
from app.data.models import ChatRequest, ChatResponse

router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    try:
        return submit_chat(request)
    except LLMProviderError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message) from exc
