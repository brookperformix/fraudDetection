from pydantic import BaseModel


class IngestionJobStatusResponse(BaseModel):
    id: int
    project_id: int
    status: str
    source_uri: str | None = None
