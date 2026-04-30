from app.core.config import settings
from app.core.llm.openai_connection import OpenAILLMConnection
from app.core.llm.openai_embeddings import OpenAIEmbeddingClient


def get_openai_llm_connection() -> OpenAILLMConnection:
    """Build an OpenAI connection from environment-backed settings."""
    if not settings.openai_api_key:
        raise ValueError("OPENAI_API_KEY is required to create an OpenAI LLM connection.")

    return OpenAILLMConnection(
        api_key=settings.openai_api_key,
        model=settings.openai_model,
        base_url=settings.openai_base_url,
    )


def get_openai_embedding_client() -> OpenAIEmbeddingClient:
    if not settings.openai_api_key:
        raise ValueError("OPENAI_API_KEY is required for OpenAI embeddings.")

    return OpenAIEmbeddingClient(
        api_key=settings.openai_api_key,
        model=settings.openai_embedding_model,
        base_url=settings.openai_base_url,
        dimensions=settings.openai_embedding_dimensions,
        batch_size=settings.openai_embedding_batch_size,
    )
