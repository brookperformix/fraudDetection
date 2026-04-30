from fastapi import HTTPException

from app.api.schemas.entities import ProjectCreate, ProjectUpdate
from app.data.models import Client, Customer, Project
from app.data.sources import get_session


def list_projects(*, limit: int, offset: int) -> list[Project]:
    db = get_session()
    try:
        return db.query(Project).order_by(Project.id).offset(offset).limit(limit).all()
    finally:
        db.close()


def create_project(payload: ProjectCreate) -> Project:
    db = get_session()
    try:
        client = db.query(Client).filter(Client.id == payload.client_id).first()
        if client is None:
            raise HTTPException(status_code=404, detail="Client not found.")

        if payload.customer_id is not None:
            customer = db.query(Customer).filter(Customer.id == payload.customer_id).first()
            if customer is None:
                raise HTTPException(status_code=404, detail="Customer not found.")
            if customer.client_id != payload.client_id:
                raise HTTPException(status_code=400, detail="Customer does not belong to specified client.")

        item = Project(
            client_id=payload.client_id,
            customer_id=payload.customer_id,
            name=payload.name,
            description=payload.description,
        )
        db.add(item)
        db.commit()
        db.refresh(item)
        return item
    finally:
        db.close()


def get_project_or_404(project_id: int) -> Project:
    db = get_session()
    try:
        item = db.query(Project).filter(Project.id == project_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Project not found.")
        return item
    finally:
        db.close()


def update_project(project_id: int, payload: ProjectUpdate) -> Project:
    db = get_session()
    try:
        item = db.query(Project).filter(Project.id == project_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Project not found.")

        if payload.customer_id is not None:
            customer = db.query(Customer).filter(Customer.id == payload.customer_id).first()
            if customer is None:
                raise HTTPException(status_code=404, detail="Customer not found.")
            if customer.client_id != item.client_id:
                raise HTTPException(status_code=400, detail="Customer does not belong to project client.")
            item.customer_id = payload.customer_id

        if payload.name is not None:
            item.name = payload.name
        if payload.description is not None:
            item.description = payload.description

        db.commit()
        db.refresh(item)
        return item
    finally:
        db.close()


def delete_project(project_id: int) -> None:
    db = get_session()
    try:
        item = db.query(Project).filter(Project.id == project_id).first()
        if item is None:
            raise HTTPException(status_code=404, detail="Project not found.")
        db.delete(item)
        db.commit()
    finally:
        db.close()
