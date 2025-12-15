"""Tests for application initialization."""

from backend.app.main import app, create_app, simulation_engine
from backend.config import get_settings


def test_app_creation() -> None:
    """Test that the app is created successfully."""
    assert app is not None
    assert app.title == "OT Simulation Platform"


def test_app_factory() -> None:
    """Test that the app factory works."""
    created_app = create_app()
    assert created_app is not None
    assert created_app.title == "OT Simulation Platform"


def test_settings_available() -> None:
    """Test that settings are available."""
    settings = get_settings()
    assert settings is not None
    assert settings.app_name == "OT Simulation Platform"
    assert settings.port == 8000


def test_simulation_engine() -> None:
    """Test that simulation engine is initialized."""
    assert simulation_engine is not None
    assert isinstance(simulation_engine.running_scenarios, dict)
