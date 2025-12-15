"""Scenarios endpoint for listing and managing simulation scenarios."""

import logging
from typing import Any

from fastapi import APIRouter

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/scenarios", tags=["scenarios"])


@router.get("")
async def list_scenarios() -> dict[str, Any]:
    """List available simulation scenarios."""
    logger.debug("Listing scenarios requested")
    return {
        "scenarios": [
            {
                "id": "scenario_001",
                "name": "Basic Network Monitoring",
                "description": "Placeholder scenario for basic network monitoring",
            },
            {
                "id": "scenario_002",
                "name": "Industrial Control System",
                "description": "Placeholder scenario for ICS simulation",
            },
            {
                "id": "scenario_003",
                "name": "SCADA System Attack",
                "description": "Placeholder scenario for SCADA vulnerability testing",
            },
        ]
    }


@router.get("/{scenario_id}")
async def get_scenario(scenario_id: str) -> dict[str, Any]:
    """Get details for a specific scenario."""
    logger.debug(f"Getting scenario details for {scenario_id}")
    return {
        "id": scenario_id,
        "name": f"Scenario {scenario_id}",
        "description": "Placeholder scenario description",
        "status": "ready",
    }
