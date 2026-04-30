from typing import Any

import httpx

from app.core.llm.errors import LLMProviderError
from app.core.llm.interface import ILLMConnection
from app.data.models import LLMQuery


class OpenAILLMConnection(ILLMConnection):
    """OpenAI-backed ILLMConnection implementation."""

    def __init__(
        self,
        api_key: str,
        model: str,
        base_url: str = "https://api.openai.com/v1",
        timeout_seconds: float = 30.0,
    ) -> None:
        if not api_key:
            raise ValueError("OpenAI API key is required.")
        if not model:
            raise ValueError("OpenAI model is required.")
        self._api_key = api_key
        self._model = model
        self._base_url = base_url.rstrip("/")
        self._timeout_seconds = timeout_seconds

    def submit(self, query: LLMQuery) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "model": self._model,
            "temperature": query.temperature,
            "messages": [],
        }

        if query.system_prompt:
            payload["messages"].append({"role": "system", "content": query.system_prompt})
        payload["messages"].append({"role": "user", "content": query.prompt})

        if query.max_tokens is not None:
            payload["max_tokens"] = query.max_tokens

        try:
            response = httpx.post(
                f"{self._base_url}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self._api_key}",
                    "Content-Type": "application/json",
                },
                json=payload,
                timeout=self._timeout_seconds,
            )
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as exc:
            detail = _extract_openai_error_message(exc.response)
            status = exc.response.status_code
            message = f"OpenAI request failed ({status}): {detail}"
            raise LLMProviderError(message=message, status_code=status) from exc
        except httpx.TimeoutException as exc:
            raise LLMProviderError(
                message="OpenAI request timed out. Please try again.",
                status_code=504,
            ) from exc
        except httpx.RequestError as exc:
            raise LLMProviderError(
                message=f"Unable to reach OpenAI: {exc}",
                status_code=502,
            ) from exc


def _extract_openai_error_message(response: httpx.Response) -> str:
    try:
        body = response.json()
    except ValueError:
        return response.text or "Unknown OpenAI error"

    if isinstance(body, dict):
        error = body.get("error")
        if isinstance(error, dict):
            message = error.get("message")
            if isinstance(message, str) and message.strip():
                return message

    return response.text or "Unknown OpenAI error"
