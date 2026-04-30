from fastapi import APIRouter, HTTPException

from app.core.services import get_ingestion_job_status
from app.data.models import IngestionJobStatusResponse

router = APIRouter(tags=["ingestion"])


@router.get("/ingestion_jobs/{ingestion_job_id}", response_model=IngestionJobStatusResponse)
def ingestion_job_status(ingestion_job_id: int) -> IngestionJobStatusResponse:
    status = get_ingestion_job_status(ingestion_job_id=ingestion_job_id)
    if status is None:
        raise HTTPException(status_code=404, detail="Ingestion job not found.")
    return status
