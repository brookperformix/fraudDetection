from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


class _StubConnection:
    def submit(self, query):  # noqa: ANN001
        return {
            "choices": [
                {
                    "message": {
                        "content": f"Echo: {query.prompt}",
                    }
                }
            ]
        }


def test_chat_route_returns_response(monkeypatch) -> None:  # noqa: ANN001
    monkeypatch.setattr(
        "app.core.orchestration.simple_chat_query.get_openai_llm_connection",
        lambda: _StubConnection(),
    )

    response = client.post(
        "/chat",
        json={"message": "hello", "chat_id": "session-1"},
    )

    assert response.status_code == 200
    assert response.json() == {
        "chat_id": "session-1",
        "response": "Echo: hello",
    }
