from app.data.models import IngestionJobStatusResponse
from app.data.sources import get_ingestion_job_by_id, get_session


def get_ingestion_job_status(*, ingestion_job_id: int) -> IngestionJobStatusResponse | None:
    db = get_session()
    try:
        job = get_ingestion_job_by_id(db=db, ingestion_job_id=ingestion_job_id)
        if job is None:
            return None
        return IngestionJobStatusResponse(
            id=job.id,
            project_id=job.project_id,
            status=job.status,
            source_uri=job.source_uri,
        )
    finally:
        db.close()
