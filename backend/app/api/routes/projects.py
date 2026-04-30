from fastapi import APIRouter, Query, Response, status

from app.api.schemas.entities import ProjectCreate, ProjectRead, ProjectUpdate
from app.core.services.projects import (
    create_project,
    delete_project,
    get_project_or_404,
    list_projects,
    update_project,
)

router = APIRouter(tags=["projects"])


@router.get("/projects", response_model=list[ProjectRead])
def projects_list(
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
) -> list[ProjectRead]:
    return list_projects(limit=limit, offset=offset)


@router.post("/projects", response_model=ProjectRead, status_code=status.HTTP_201_CREATED)
def projects_create(payload: ProjectCreate) -> ProjectRead:
    return create_project(payload)


@router.get("/projects/{project_id}", response_model=ProjectRead)
def projects_get(project_id: int) -> ProjectRead:
    return get_project_or_404(project_id)


@router.patch("/projects/{project_id}", response_model=ProjectRead)
def projects_update(project_id: int, payload: ProjectUpdate) -> ProjectRead:
    return update_project(project_id, payload)


@router.delete("/projects/{project_id}", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
def projects_delete(project_id: int) -> Response:
    delete_project(project_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
