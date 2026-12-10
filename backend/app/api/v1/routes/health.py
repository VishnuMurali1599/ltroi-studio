from fastapi import APIRouter, status 

from app.core.config import settings
from app.schemas.health import HealthResponse


router = APIRouter()


@router.get(
    "/health",
    response_model=HealthResponse
)
def health_check():
    return HealthResponse(
        status="healthy",
        application=settings.app_name,
        version=settings.app_version,
        message="LTROI Studio backend is running"
    )
