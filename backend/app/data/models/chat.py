from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Incoming chat request payload."""

    message: str = Field(min_length=1)
    chat_id: str | None = None
    project_id: int | None = Field(
        default=None,
        description="When set, retrieve similar document chunks for this project and ground the answer (RAG).",
    )


class ChatResponse(BaseModel):
    """Outbound chat response payload."""

    chat_id: str | None = None
    response: str
