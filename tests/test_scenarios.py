"""Tests for scenarios endpoint."""

import pytest
from fastapi.testclient import TestClient

from backend.app.main import app


@pytest.fixture
def client():
    """Create a test client."""
    return TestClient(app)


def test_list_scenarios(client: TestClient) -> None:
    """Test listing scenarios endpoint."""
    response = client.get("/scenarios")
    assert response.status_code == 200
    data = response.json()
    assert "scenarios" in data
    assert isinstance(data["scenarios"], list)
    assert len(data["scenarios"]) > 0


def test_get_scenario(client: TestClient) -> None:
    """Test getting a specific scenario."""
    response = client.get("/scenarios/scenario_001")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == "scenario_001"
    assert "name" in data
    assert "description" in data
