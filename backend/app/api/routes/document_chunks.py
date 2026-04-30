from fastapi import APIRouter, Query, Response, status

from app.api.schemas.entities import DocumentChunkCreate, DocumentChunkRead, DocumentChunkUpdate
from app.core.services.document_chunks import (
    create_document_chunk,
    delete_document_chunk,
    get_document_chunk_or_404,
    list_document_chunks,
    update_document_chunk,
)

router = APIRouter(tags=["document_chunks"])


@router.get("/document_chunks", response_model=list[DocumentChunkRead])
def document_chunks_list(
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    document_id: int | None = Query(default=None, description="Filter by parent document id."),
) -> list[DocumentChunkRead]:
    return list_document_chunks(limit=limit, offset=offset, document_id=document_id)


@router.post("/document_chunks", response_model=DocumentChunkRead, status_code=status.HTTP_201_CREATED)
def document_chunks_create(payload: DocumentChunkCreate) -> DocumentChunkRead:
    return create_document_chunk(payload)


@router.get("/document_chunks/{document_chunk_id}", response_model=DocumentChunkRead)
def document_chunks_get(document_chunk_id: int) -> DocumentChunkRead:
    return get_document_chunk_or_404(document_chunk_id)


@router.patch("/document_chunks/{document_chunk_id}", response_model=DocumentChunkRead)
def document_chunks_update(document_chunk_id: int, payload: DocumentChunkUpdate) -> DocumentChunkRead:
    return update_document_chunk(document_chunk_id, payload)


@router.delete("/document_chunks/{document_chunk_id}", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
def document_chunks_delete(document_chunk_id: int) -> Response:
    delete_document_chunk(document_chunk_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
