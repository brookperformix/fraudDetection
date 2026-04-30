import io
import zipfile

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_upload_zip_accepts_valid_zip(monkeypatch) -> None:  # noqa: ANN001
    class _StubSession:
        def close(self) -> None:
            return None

    class _StubJob:
        id = 123

    monkeypatch.setattr(
        "app.core.orchestration.upload_zip.upload_bytes",
        lambda **_: None,
    )
    monkeypatch.setattr(
        "app.core.orchestration.upload_zip.get_session",
        lambda: _StubSession(),
    )
    monkeypatch.setattr(
        "app.core.orchestration.upload_zip.create_ingestion_job",
        lambda **_: _StubJob(),
    )

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr("readme.txt", "hello")
    buf.seek(0)

    response = client.post(
        "/upload_zip",
        data={"client_id": "1", "customer_id": "2", "project_id": "3"},
        files={"file": ("sample.zip", buf.getvalue(), "application/zip")},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "accepted"
    assert body["client_id"] == 1
    assert body["customer_id"] == 2
    assert body["project_id"] == 3
    assert body["ingestion_job_id"] == 123
    assert body["filename"] == "sample.zip"
    assert body["size_bytes"] > 0


def test_upload_zip_rejects_non_zip_extension() -> None:
    response = client.post(
        "/upload_zip",
        data={"client_id": "1", "customer_id": "2", "project_id": "3"},
        files={"file": ("not-a-zip.txt", b"hello", "text/plain")},
    )
    assert response.status_code == 400
