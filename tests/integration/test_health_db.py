"""Integration test verifying /health against the live PostgreSQL container."""

import pytest
from fastapi.testclient import TestClient

from ai_bio_lab.api.main import create_app


@pytest.mark.integration
def test_health_connects_to_live_postgres() -> None:
    app = create_app()
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}
