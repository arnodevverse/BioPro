"""Health check endpoint verifying service and PostgreSQL readiness."""

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from ai_bio_lab.application.ports.health import DatabaseHealthPort
from ai_bio_lab.infrastructure.db.health import SqlAlchemyHealthAdapter
from ai_bio_lab.infrastructure.db.session import SessionLocal

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    """Structured response payload for service health checks."""

    status: str
    database: str


def get_health_checker() -> DatabaseHealthPort:
    """Wire the concrete PostgreSQL health adapter for FastAPI dependency injection."""
    return SqlAlchemyHealthAdapter(SessionLocal)


@router.get(
    "/health",
    response_model=HealthResponse,
    responses={status.HTTP_503_SERVICE_UNAVAILABLE: {"model": HealthResponse}},
)
def health_check(
    checker: DatabaseHealthPort = Depends(get_health_checker),
) -> HealthResponse | JSONResponse:
    """Verify API responsiveness and PostgreSQL connectivity."""
    if checker.is_healthy():
        return HealthResponse(status="ok", database="connected")

    payload = HealthResponse(status="degraded", database="unreachable")
    return JSONResponse(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        content=payload.model_dump(),
    )
