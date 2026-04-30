from fastapi import APIRouter

from app.api.routes.chat import router as chat_router
from app.api.routes.clients import router as clients_router
from app.api.routes.customers import router as customers_router
from app.api.routes.document_chunks import router as document_chunks_router
from app.api.routes.documents import router as documents_router
from app.api.routes.health import router as health_router
from app.api.routes.ingestion_jobs import router as ingestion_jobs_router
from app.api.routes.projects import router as projects_router
from app.api.routes.upload_zip import router as upload_zip_router

router = APIRouter()
router.include_router(chat_router)
router.include_router(clients_router)
router.include_router(customers_router)
router.include_router(documents_router)
router.include_router(document_chunks_router)
router.include_router(health_router)
router.include_router(ingestion_jobs_router)
router.include_router(projects_router)
router.include_router(upload_zip_router)
