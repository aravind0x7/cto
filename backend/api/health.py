"""Health check endpoint."""

import logging
from typing import Any

from fastapi import APIRouter

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/health", tags=["health"])


@router.get("")
async def health_check() -> dict[str, Any]:
    """Health check endpoint that returns the current status."""
    logger.debug("Health check requested")
    return {
        "status": "healthy",
        "message": "OT Simulation Platform is running",
    }
