from types import SimpleNamespace

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


class _StubEmbed:
    def embed_texts(self, texts: list[str]) -> list[list[float]]:  # noqa: ARG002
        return [[0.01] * 1536]


class _StubLLM:
    def __init__(self) -> None:
        self.last_query = None

    def submit(self, query):  # noqa: ANN001
        self.last_query = query
        return {"choices": [{"message": {"content": "Answer"}}]}


def test_chat_with_project_id_uses_rag_and_includes_chunk_context(monkeypatch) -> None:  # noqa: ANN001
    stub_llm = _StubLLM()
    chunk = SimpleNamespace(
        id=7,
        document_id=3,
        chunk_index=0,
        content="Stormwater work is scheduled for Q3.",
    )

    monkeypatch.setattr(
        "app.core.orchestration.rag_chat_query.get_openai_embedding_client",
        lambda: _StubEmbed(),
    )
    monkeypatch.setattr(
        "app.core.orchestration.rag_chat_query.search_similar_chunks_by_project",
        lambda **kwargs: [chunk],
    )
    monkeypatch.setattr(
        "app.core.orchestration.rag_chat_query.get_openai_llm_connection",
        lambda: stub_llm,
    )

    response = client.post(
        "/chat",
        json={"message": "When is stormwater work?", "project_id": 42, "chat_id": "c1"},
    )

    assert response.status_code == 200
    assert response.json() == {"chat_id": "c1", "response": "Answer"}
    assert stub_llm.last_query is not None
    assert "Stormwater work" in (stub_llm.last_query.system_prompt or "")
    assert stub_llm.last_query.prompt == "When is stormwater work?"
