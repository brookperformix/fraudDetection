from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_ingestion_job_status_route_returns_404_when_missing(monkeypatch) -> None:  # noqa: ANN001
    monkeypatch.setattr(
        "app.api.routes.ingestion_jobs.get_ingestion_job_status",
        lambda **_: None,
    )

    response = client.get("/ingestion_jobs/99999")
    assert response.status_code == 404
