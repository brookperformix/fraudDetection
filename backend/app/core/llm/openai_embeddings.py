from __future__ import annotations

from typing import Any

import httpx

from app.core.llm.errors import LLMProviderError


class OpenAIEmbeddingClient:
    """Calls OpenAI's `/v1/embeddings` API."""

    def __init__(
        self,
        *,
        api_key: str,
        model: str,
        base_url: str = "https://api.openai.com/v1",
        dimensions: int,
        batch_size: int = 64,
        timeout_seconds: float = 120.0,
    ) -> None:
        if not api_key:
            raise ValueError("OpenAI API key is required.")
        if not model:
            raise ValueError("OpenAI embedding model is required.")
        if dimensions < 1:
            raise ValueError("Embedding dimensions must be positive.")
        if batch_size < 1:
            raise ValueError("Embedding batch size must be positive.")
        self._api_key = api_key
        self._model = model
        self._base_url = base_url.rstrip("/")
        self._dimensions = dimensions
        self._batch_size = batch_size
        self._timeout_seconds = timeout_seconds

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        result: list[list[float]] = []
        for i in range(0, len(texts), self._batch_size):
            batch = texts[i : i + self._batch_size]
            result.extend(self._embed_batch(batch))
        return result

    def _embed_batch(self, texts: list[str]) -> list[list[float]]:
        payload: dict[str, Any] = {
            "model": self._model,
            "input": texts,
            "dimensions": self._dimensions,
        }
        try:
            response = httpx.post(
                f"{self._base_url}/embeddings",
                headers={
                    "Authorization": f"Bearer {self._api_key}",
                    "Content-Type": "application/json",
                },
                json=payload,
                timeout=self._timeout_seconds,
            )
            response.raise_for_status()
            body = response.json()
        except httpx.HTTPStatusError as exc:
            detail = _extract_openai_error_message(exc.response)
            status = exc.response.status_code
            message = f"OpenAI embeddings request failed ({status}): {detail}"
            raise LLMProviderError(message=message, status_code=status) from exc
        except httpx.TimeoutException as exc:
            raise LLMProviderError(
                message="OpenAI embeddings request timed out. Please try again.",
                status_code=504,
            ) from exc
        except httpx.RequestError as exc:
            raise LLMProviderError(
                message=f"Unable to reach OpenAI: {exc}",
                status_code=502,
            ) from exc

        data = body.get("data")
        if not isinstance(data, list):
            raise LLMProviderError(
                message="OpenAI embeddings response missing data array.",
                status_code=502,
            )

        indexed: list[tuple[int, list[float]]] = []
        for item in data:
            if not isinstance(item, dict):
                continue
            idx = item.get("index")
            emb = item.get("embedding")
            if isinstance(idx, int) and isinstance(emb, list):
                floats = [float(x) for x in emb]
                indexed.append((idx, floats))

        indexed.sort(key=lambda t: t[0])
        ordered = [emb for _, emb in indexed]
        if len(ordered) != len(texts):
            raise LLMProviderError(
                message="OpenAI embeddings count does not match input batch size.",
                status_code=502,
            )
        return ordered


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
