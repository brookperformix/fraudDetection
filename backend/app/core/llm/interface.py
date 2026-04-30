from abc import ABC, abstractmethod
from typing import Any

from app.data.models import LLMQuery


class ILLMConnection(ABC):
    """Contract for all LLM provider connections."""

    @abstractmethod
    def submit(self, query: LLMQuery) -> dict[str, Any]:
        """Submit a normalized query and return provider response payload."""
        raise NotImplementedError
