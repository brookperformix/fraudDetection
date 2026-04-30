from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.data.models import IngestionJob


def create_ingestion_job(*, db: Session, project_id: int, source_uri: str, status: str = "queued") -> IngestionJob:
    job = IngestionJob(project_id=project_id, source_uri=source_uri, status=status)
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


def get_ingestion_job_by_id(*, db: Session, ingestion_job_id: int) -> IngestionJob | None:
    return db.query(IngestionJob).filter(IngestionJob.id == ingestion_job_id).first()


def claim_next_queued_ingestion_job(*, db: Session) -> IngestionJob | None:
    job = (
        db.query(IngestionJob)
        .filter(IngestionJob.status == "queued")
        .order_by(IngestionJob.id)
        .with_for_update(skip_locked=True)
        .first()
    )
    if job is None:
        return None

    job.status = "running"
    job.started_at = datetime.now(UTC)
    db.commit()
    db.refresh(job)
    return job


def mark_ingestion_job_succeeded(*, db: Session, job: IngestionJob) -> IngestionJob:
    job.status = "succeeded"
    job.completed_at = datetime.now(UTC)
    db.commit()
    db.refresh(job)
    return job


def mark_ingestion_job_failed(*, db: Session, job: IngestionJob) -> IngestionJob:
    job.status = "failed"
    job.completed_at = datetime.now(UTC)
    db.commit()
    db.refresh(job)
    return job
