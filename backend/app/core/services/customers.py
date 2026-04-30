from fastapi import HTTPException

from app.api.schemas.entities import CustomerCreate, CustomerUpdate
from app.data.models import Client, Customer
from app.data.sources import get_session


def list_customers(*, limit: int, offset: int) -> list[Customer]:
    db = get_session()
    try:
        return db.query(Customer).order_by(Customer.id).offset(offset).limit(limit).all()
    finally:
        db.close()


def create_customer(payload: CustomerCreate) -> Customer:
    db = get_session()
    try:
        client = db.query(Client).filter(Client.id == payload.client_id).first()
        if client is None:
            raise HTTPException(status_code=404, detail="Client not found.")

        item = Customer(
            client_id=payload.client_id,
            name=payload.name,
            external_ref=payload.external_ref,
        )
        db.add(item)
        db.commit()
        db.refresh(item)
        return item
    finally:
        db.close()


def get_customer_or_404(customer_id: int) -> Customer:
    db = get_session()
    try:
        item = db.query(Customer).filter(Customer.id == customer_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Customer not found.")
        return item
    finally:
        db.close()


def update_customer(customer_id: int, payload: CustomerUpdate) -> Customer:
    db = get_session()
    try:
        item = db.query(Customer).filter(Customer.id == customer_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Customer not found.")
        if payload.name is not None:
            item.name = payload.name
        if payload.external_ref is not None:
            item.external_ref = payload.external_ref
        db.commit()
        db.refresh(item)
        return item
    finally:
        db.close()


def delete_customer(customer_id: int) -> None:
    db = get_session()
    try:
        item = db.query(Customer).filter(Customer.id == customer_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Customer not found.")
        db.delete(item)
        db.commit()
    finally:
        db.close()
