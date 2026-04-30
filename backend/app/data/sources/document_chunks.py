from sqlalchemy import select
from sqlalchemy.orm import Session

from app.data.models import Document, DocumentChunk


def search_similar_chunks_by_project(
    *,
    db: Session,
    project_id: int,
    query_embedding: list[float],
    limit: int,
) -> list[DocumentChunk]:
    """Return chunk rows most similar to `query_embedding` (cosine distance), scoped to a project."""
    stmt = (
        select(DocumentChunk)
        .join(Document, DocumentChunk.document_id == Document.id)
        .where(Document.project_id == project_id)
        .where(DocumentChunk.embedding.isnot(None))
        .order_by(DocumentChunk.embedding.cosine_distance(query_embedding))
        .limit(limit)
    )
    return list(db.scalars(stmt).all())


def insert_document_chunks(
    *,
    db: Session,
    document_id: int,
    chunk_texts: list[str],
    embeddings: list[list[float]],
) -> None:
    if len(chunk_texts) != len(embeddings):
        raise ValueError("chunk_texts and embeddings must have the same length.")

    for idx, (content, vector) in enumerate(zip(chunk_texts, embeddings, strict=True)):
        db.add(
            DocumentChunk(
                document_id=document_id,
                chunk_index=idx,
                content=content,
                embedding=vector,
            )
        )
