from pydantic import BaseModel, Field


class UploadZipResponse(BaseModel):
    """Result of accepting a ZIP upload (MVP stub; ingestion steps follow later)."""

    status: str = Field(default="accepted")
    client_id: int
    customer_id: int
    project_id: int
    ingestion_job_id: int
    filename: str
    size_bytes: int
