from datetime import UTC, datetime
from uuid import uuid4

from app.core.config import settings
from app.data.sources import create_ingestion_job, get_session, upload_bytes
from app.data.models.upload_zip import UploadZipResponse


class UploadZip:
    """
    Orchestrates ZIP ingestion for a project.

    MVP: receives validated payload from the service; full unpack/parse/persist
    will be added here later.
    """

    def run(
        self,
        *,
        client_id: int,
        customer_id: int,
        project_id: int,
        filename: str,
        file_bytes: bytes,
    ) -> UploadZipResponse:
        timestamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
        key = (
            f"tmp/client-{client_id}/customer-{customer_id}/project-{project_id}/"
            f"{timestamp}-{uuid4().hex}-{filename}"
        )
        upload_bytes(key=key, payload=file_bytes, content_type="application/zip")
        source_uri = f"s3://{settings.aws_s3_bucket_name}/{key}"

        db = get_session()
        try:
            ingestion_job = create_ingestion_job(
                db=db,
                project_id=project_id,
                source_uri=source_uri,
                status="queued",
            )
        finally:
            db.close()

        return UploadZipResponse(
            status="accepted",
            client_id=client_id,
            customer_id=customer_id,
            project_id=project_id,
            ingestion_job_id=ingestion_job.id,
            filename=filename,
            size_bytes=len(file_bytes),
        )
