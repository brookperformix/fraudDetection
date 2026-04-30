from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ClientCreate(BaseModel):
    name: str


class ClientUpdate(BaseModel):
    name: str | None = None


class ClientRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    created_at: datetime


class CustomerCreate(BaseModel):
    client_id: int
    name: str
    external_ref: str | None = None


class CustomerUpdate(BaseModel):
    name: str | None = None
    external_ref: str | None = None


class CustomerRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    client_id: int
    name: str
    external_ref: str | None
    created_at: datetime


class ProjectCreate(BaseModel):
    client_id: int
    customer_id: int | None = None
    name: str
    description: str | None = None


class ProjectUpdate(BaseModel):
    customer_id: int | None = None
    name: str | None = None
    description: str | None = None


class ProjectRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    client_id: int
    customer_id: int | None
    name: str
    description: str | None
    created_at: datetime


class DocumentCreate(BaseModel):
    project_id: int
    ingestion_job_id: int | None = None
    title: str
    source_uri: str | None = None
    content_type: str | None = None


class DocumentUpdate(BaseModel):
    title: str | None = None
    source_uri: str | None = None
    content_type: str | None = None


class DocumentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    project_id: int
    ingestion_job_id: int | None
    title: str
    source_uri: str | None
    content_type: str | None
    created_at: datetime


class DocumentChunkCreate(BaseModel):
    document_id: int
    chunk_index: int
    content: str
    embedding: list[float] | None = None
    embedding_ref: str | None = None


class DocumentChunkUpdate(BaseModel):
    chunk_index: int | None = None
    content: str | None = None
    embedding: list[float] | None = None
    embedding_ref: str | None = None


class DocumentChunkRead(BaseModel):
    """API shape for chunks; omits `embedding` vectors to keep payloads small."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    document_id: int
    chunk_index: int
    content: str
    embedding_ref: str | None
    created_at: datetime
