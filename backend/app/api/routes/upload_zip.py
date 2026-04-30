from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.core.services.upload_zip import UploadZipService
from app.data.models.upload_zip import UploadZipResponse

router = APIRouter(tags=["ingestion"])

_MAX_ZIP_BYTES = 100 * 1024 * 1024  # 100 MiB guardrail for MVP


@router.post("/upload_zip", response_model=UploadZipResponse)
async def upload_zip(
    file: UploadFile = File(..., description="ZIP archive to ingest"),
    client_id: int = Form(..., description="Client identifier"),
    customer_id: int = Form(..., description="Customer identifier"),
    project_id: int = Form(..., description="Project identifier"),
) -> UploadZipResponse:
    if not file.filename or not file.filename.lower().endswith(".zip"):
        raise HTTPException(
            status_code=400,
            detail="Uploaded file must be a .zip archive.",
        )

    file_bytes = await file.read()
    if len(file_bytes) == 0:
        raise HTTPException(status_code=400, detail="ZIP file is empty.")
    if len(file_bytes) > _MAX_ZIP_BYTES:
        raise HTTPException(status_code=413, detail="ZIP file exceeds maximum allowed size.")

    if not file_bytes.startswith(b"PK"):
        raise HTTPException(status_code=400, detail="File does not look like a valid ZIP archive.")

    service = UploadZipService()
    return service.submit(
        client_id=client_id,
        customer_id=customer_id,
        project_id=project_id,
        filename=file.filename,
        file_bytes=file_bytes,
    )
