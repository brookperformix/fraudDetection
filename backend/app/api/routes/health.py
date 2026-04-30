from fastapi import APIRouter
from pydantic import BaseModel

from app.core.services.health import get_health_status


class HealthResponse(BaseModel):
    status: str


router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse.model_validate(get_health_status())
