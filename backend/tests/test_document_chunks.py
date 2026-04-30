from fastapi import HTTPException
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_document_chunk_get_returns_404_when_missing(monkeypatch) -> None:  # noqa: ANN001
    def not_found(_id: int) -> None:
        raise HTTPException(status_code=404, detail="Document chunk not found.")

    monkeypatch.setattr(
        "app.api.routes.document_chunks.get_document_chunk_or_404",
        not_found,
    )

    response = client.get("/document_chunks/99999")
    assert response.status_code == 404
