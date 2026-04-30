from fastapi import HTTPException

from app.api.schemas.entities import DocumentChunkCreate, DocumentChunkUpdate
from app.data.models import Document, DocumentChunk
from app.data.models.entities import DOCUMENT_CHUNK_EMBEDDING_DIM
from app.data.sources import get_session


def _validate_embedding_vector(value: list[float] | None) -> None:
    if value is None:
        return
    if len(value) != DOCUMENT_CHUNK_EMBEDDING_DIM:
        raise HTTPException(
            status_code=400,
            detail=f"Embedding must have length {DOCUMENT_CHUNK_EMBEDDING_DIM}.",
        )


def list_document_chunks(*, limit: int, offset: int, document_id: int | None) -> list[DocumentChunk]:
    db = get_session()
    try:
        q = db.query(DocumentChunk).order_by(DocumentChunk.id)
        if document_id is not None:
            q = q.filter(DocumentChunk.document_id == document_id)
        return q.offset(offset).limit(limit).all()
    finally:
        db.close()


def create_document_chunk(payload: DocumentChunkCreate) -> DocumentChunk:
    db = get_session()
    try:
        document = db.query(Document).filter(Document.id == payload.document_id).first()
        if document is None:
            raise HTTPException(status_code=404, detail="Document not found.")

        duplicate = (
            db.query(DocumentChunk)
            .filter(
                DocumentChunk.document_id == payload.document_id,
                DocumentChunk.chunk_index == payload.chunk_index,
            )
            .first()
        )
        if duplicate is not None:
            raise HTTPException(status_code=400, detail="Chunk index already exists for this document.")

        _validate_embedding_vector(payload.embedding)

        item = DocumentChunk(
            document_id=payload.document_id,
            chunk_index=payload.chunk_index,
            content=payload.content,
            embedding=payload.embedding,
            embedding_ref=payload.embedding_ref,
        )
        db.add(item)
        db.commit()
        db.refresh(item)
        return item
    finally:
        db.close()


def get_document_chunk_or_404(document_chunk_id: int) -> DocumentChunk:
    db = get_session()
    try:
        item = db.query(DocumentChunk).filter(DocumentChunk.id == document_chunk_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Document chunk not found.")
        return item
    finally:
        db.close()


def update_document_chunk(document_chunk_id: int, payload: DocumentChunkUpdate) -> DocumentChunk:
    db = get_session()
    try:
        item = db.query(DocumentChunk).filter(DocumentChunk.id == document_chunk_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Document chunk not found.")

        data = payload.model_dump(exclude_unset=True)
        if "embedding" in data:
            _validate_embedding_vector(data["embedding"])

        if "chunk_index" in data:
            new_index = data["chunk_index"]
            if new_index is None:
                raise HTTPException(status_code=400, detail="chunk_index cannot be null.")
            conflict = (
                db.query(DocumentChunk)
                .filter(
                    DocumentChunk.document_id == item.document_id,
                    DocumentChunk.chunk_index == new_index,
                    DocumentChunk.id != item.id,
                )
                .first()
            )
            if conflict is not None:
                raise HTTPException(status_code=400, detail="Chunk index already exists for this document.")

        for key, value in data.items():
            setattr(item, key, value)

        db.commit()
        db.refresh(item)
        return item
    finally:
        db.close()


def delete_document_chunk(document_chunk_id: int) -> None:
    db = get_session()
    try:
        item = db.query(DocumentChunk).filter(DocumentChunk.id == document_chunk_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Document chunk not found.")
        db.delete(item)
        db.commit()
    finally:
        db.close()
