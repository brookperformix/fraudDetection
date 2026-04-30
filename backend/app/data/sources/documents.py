from sqlalchemy.orm import Session

from app.data.models import Document


def create_document(
    *,
    db: Session,
    project_id: int,
    ingestion_job_id: int | None,
    title: str,
    source_uri: str | None,
    content_type: str | None,
) -> Document:
    item = Document(
        project_id=project_id,
        ingestion_job_id=ingestion_job_id,
        title=title,
        source_uri=source_uri,
        content_type=content_type,
    )
    db.add(item)
    db.flush()
    db.refresh(item)
    return item
