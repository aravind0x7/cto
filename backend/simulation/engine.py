"""Core simulation engine for OT environment simulation."""

import logging
from typing import Any

logger = logging.getLogger(__name__)


class SimulationEngine:
    """Core engine for managing OT environment simulations."""

    def __init__(self) -> None:
        """Initialize the simulation engine."""
        self.running_scenarios: dict[str, Any] = {}
        logger.info("SimulationEngine initialized")

    def start_scenario(self, scenario_id: str) -> bool:
        """Start a simulation scenario."""
        logger.info(f"Starting scenario: {scenario_id}")
        self.running_scenarios[scenario_id] = {
            "status": "running",
            "scenario_id": scenario_id,
        }
        return True

    def stop_scenario(self, scenario_id: str) -> bool:
        """Stop a running simulation scenario."""
        logger.info(f"Stopping scenario: {scenario_id}")
        if scenario_id in self.running_scenarios:
            del self.running_scenarios[scenario_id]
        return True

    def get_scenario_status(self, scenario_id: str) -> dict[str, Any] | None:
        """Get the status of a running scenario."""
        return self.running_scenarios.get(scenario_id)
