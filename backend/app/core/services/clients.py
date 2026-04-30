from fastapi import HTTPException

from app.api.schemas.entities import ClientCreate, ClientUpdate
from app.data.models import Client
from app.data.sources import get_session


def list_clients(*, limit: int, offset: int) -> list[Client]:
    db = get_session()
    try:
        return db.query(Client).order_by(Client.id).offset(offset).limit(limit).all()
    finally:
        db.close()


def create_client(payload: ClientCreate) -> Client:
    db = get_session()
    try:
        item = Client(name=payload.name)
        db.add(item)
        db.commit()
        db.refresh(item)
        return item
    finally:
        db.close()


def get_client_or_404(client_id: int) -> Client:
    db = get_session()
    try:
        item = db.query(Client).filter(Client.id == client_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Client not found.")
        return item
    finally:
        db.close()


def update_client(client_id: int, payload: ClientUpdate) -> Client:
    db = get_session()
    try:
        item = db.query(Client).filter(Client.id == client_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Client not found.")
        if payload.name is not None:
            item.name = payload.name
        db.commit()
        db.refresh(item)
        return item
    finally:
        db.close()


def delete_client(client_id: int) -> None:
    db = get_session()
    try:
        item = db.query(Client).filter(Client.id == client_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Client not found.")
        db.delete(item)
        db.commit()
    finally:
        db.close()
