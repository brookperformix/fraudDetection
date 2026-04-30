from app.core.orchestration.upload_zip import UploadZip
from app.data.models.upload_zip import UploadZipResponse


class UploadZipService:
    """Service entry point for ZIP uploads; delegates to orchestration."""

    def submit(
        self,
        *,
        client_id: int,
        customer_id: int,
        project_id: int,
        filename: str,
        file_bytes: bytes,
    ) -> UploadZipResponse:
        orchestrator = UploadZip()
        return orchestrator.run(
            client_id=client_id,
            customer_id=customer_id,
            project_id=project_id,
            filename=filename,
            file_bytes=file_bytes,
        )
