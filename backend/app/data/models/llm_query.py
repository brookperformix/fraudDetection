from pydantic import BaseModel, Field


class LLMQuery(BaseModel):
    """Normalized input payload for LLM providers."""

    prompt: str = Field(min_length=1)
    system_prompt: str | None = None
    temperature: float = Field(default=0.2, ge=0.0, le=2.0)
    max_tokens: int | None = Field(default=None, ge=1)
