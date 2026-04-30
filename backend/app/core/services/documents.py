from fastapi import HTTPException

from app.api.schemas.entities import DocumentCreate, DocumentUpdate
from app.data.models import Document, IngestionJob, Project
from app.data.sources import get_session


def list_documents(*, limit: int, offset: int) -> list[Document]:
    db = get_session()
    try:
        return db.query(Document).order_by(Document.id).offset(offset).limit(limit).all()
    finally:
        db.close()


def create_document(payload: DocumentCreate) -> Document:
    db = get_session()
    try:
        project = db.query(Project).filter(Project.id == payload.project_id).first()
        if project is None:
            raise HTTPException(status_code=404, detail="Project not found.")

        if payload.ingestion_job_id is not None:
            job = db.query(IngestionJob).filter(IngestionJob.id == payload.ingestion_job_id).first()
            if job is None:
                raise HTTPException(status_code=404, detail="Ingestion job not found.")
            if job.project_id != payload.project_id:
                raise HTTPException(status_code=400, detail="Ingestion job does not belong to project.")

        item = Document(
            project_id=payload.project_id,
            ingestion_job_id=payload.ingestion_job_id,
            title=payload.title,
            source_uri=payload.source_uri,
            content_type=payload.content_type,
        )
        db.add(item)
        db.commit()
        db.refresh(item)
        return item
    finally:
        db.close()


def get_document_or_404(document_id: int) -> Document:
    db = get_session()
    try:
        item = db.query(Document).filter(Document.id == document_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Document not found.")
        return item
    finally:
        db.close()


def update_document(document_id: int, payload: DocumentUpdate) -> Document:
    db = get_session()
    try:
        item = db.query(Document).filter(Document.id == document_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Document not found.")
        if payload.title is not None:
            item.title = payload.title
        if payload.source_uri is not None:
            item.source_uri = payload.source_uri
        if payload.content_type is not None:
            item.content_type = payload.content_type
        db.commit()
        db.refresh(item)
        return item
    finally:
        db.close()


def delete_document(document_id: int) -> None:
    db = get_session()
    try:
        item = db.query(Document).filter(Document.id == document_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Document not found.")
        db.delete(item)
        db.commit()
    finally:
        db.close()
