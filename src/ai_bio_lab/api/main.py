"""FastAPI application entrypoint."""

from fastapi import FastAPI

from ai_bio_lab.api.routes.health import router as health_router
from ai_bio_lab.infrastructure.config import get_settings


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""
    settings = get_settings()
    application = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        description=(
            "Research decision-support backend for laboratory protocol variations "
            "and evidence-backed hypothesis generation."
        ),
    )
    application.include_router(health_router)
    return application


app = create_app()
