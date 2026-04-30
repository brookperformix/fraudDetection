from fastapi import APIRouter, Query, Response, status

from app.api.schemas.entities import DocumentCreate, DocumentRead, DocumentUpdate
from app.core.services.documents import (
    create_document,
    delete_document,
    get_document_or_404,
    list_documents,
    update_document,
)

router = APIRouter(tags=["documents"])


@router.get("/documents", response_model=list[DocumentRead])
def documents_list(
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
) -> list[DocumentRead]:
    return list_documents(limit=limit, offset=offset)


@router.post("/documents", response_model=DocumentRead, status_code=status.HTTP_201_CREATED)
def documents_create(payload: DocumentCreate) -> DocumentRead:
    return create_document(payload)


@router.get("/documents/{document_id}", response_model=DocumentRead)
def documents_get(document_id: int) -> DocumentRead:
    return get_document_or_404(document_id)


@router.patch("/documents/{document_id}", response_model=DocumentRead)
def documents_update(document_id: int, payload: DocumentUpdate) -> DocumentRead:
    return update_document(document_id, payload)


@router.delete("/documents/{document_id}", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
def documents_delete(document_id: int) -> Response:
    delete_document(document_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
