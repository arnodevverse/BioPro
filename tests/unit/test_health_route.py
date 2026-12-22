"""Unit tests for the /health endpoint using stubbed DatabaseHealthPort adapters."""

from fastapi.testclient import TestClient

from ai_bio_lab.api.main import create_app
from ai_bio_lab.api.routes.health import get_health_checker


class _FakeHealthyChecker:
    def is_healthy(self) -> bool:
        return True


class _FakeUnhealthyChecker:
    def is_healthy(self) -> bool:
        return False


def test_health_returns_200_when_database_is_reachable() -> None:
    app = create_app()
    app.dependency_overrides[get_health_checker] = lambda: _FakeHealthyChecker()
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}


def test_health_returns_503_when_database_is_unreachable() -> None:
    app = create_app()
    app.dependency_overrides[get_health_checker] = lambda: _FakeUnhealthyChecker()
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json() == {"status": "degraded", "database": "unreachable"}
