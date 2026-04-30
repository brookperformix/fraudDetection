from fastapi import APIRouter, Query, Response, status

from app.api.schemas.entities import ClientCreate, ClientRead, ClientUpdate
from app.core.services.clients import (
    create_client,
    delete_client,
    get_client_or_404,
    list_clients,
    update_client,
)

router = APIRouter(tags=["clients"])


@router.get("/clients", response_model=list[ClientRead])
def clients_list(
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
) -> list[ClientRead]:
    return list_clients(limit=limit, offset=offset)


@router.post("/clients", response_model=ClientRead, status_code=status.HTTP_201_CREATED)
def clients_create(payload: ClientCreate) -> ClientRead:
    return create_client(payload)


@router.get("/clients/{client_id}", response_model=ClientRead)
def clients_get(client_id: int) -> ClientRead:
    return get_client_or_404(client_id)


@router.patch("/clients/{client_id}", response_model=ClientRead)
def clients_update(client_id: int, payload: ClientUpdate) -> ClientRead:
    return update_client(client_id, payload)


@router.delete("/clients/{client_id}", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
def clients_delete(client_id: int) -> Response:
    delete_client(client_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
