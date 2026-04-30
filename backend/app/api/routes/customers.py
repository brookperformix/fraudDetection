from fastapi import APIRouter, Query, Response, status

from app.api.schemas.entities import CustomerCreate, CustomerRead, CustomerUpdate
from app.core.services.customers import (
    create_customer,
    delete_customer,
    get_customer_or_404,
    list_customers,
    update_customer,
)

router = APIRouter(tags=["customers"])


@router.get("/customers", response_model=list[CustomerRead])
def customers_list(
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
) -> list[CustomerRead]:
    return list_customers(limit=limit, offset=offset)


@router.post("/customers", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
def customers_create(payload: CustomerCreate) -> CustomerRead:
    return create_customer(payload)


@router.get("/customers/{customer_id}", response_model=CustomerRead)
def customers_get(customer_id: int) -> CustomerRead:
    return get_customer_or_404(customer_id)


@router.patch("/customers/{customer_id}", response_model=CustomerRead)
def customers_update(customer_id: int, payload: CustomerUpdate) -> CustomerRead:
    return update_customer(customer_id, payload)


@router.delete("/customers/{customer_id}", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
def customers_delete(customer_id: int) -> Response:
    delete_customer(customer_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
