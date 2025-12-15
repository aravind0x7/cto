"""Protocol handlers for various OT protocols."""

import logging
from enum import Enum
from typing import Any

logger = logging.getLogger(__name__)


class ProtocolType(str, Enum):
    """Supported OT protocol types."""

    MODBUS = "modbus"
    PROFINET = "profinet"
    OPCUA = "opcua"
    DNP3 = "dnp3"


class ProtocolHandler:
    """Base handler for OT protocols."""

    def __init__(self, protocol_type: ProtocolType) -> None:
        """Initialize protocol handler."""
        self.protocol_type = protocol_type
        logger.info(f"Initialized handler for protocol: {protocol_type}")

    def parse_message(self, data: bytes) -> dict[str, Any]:
        """Parse a protocol message from raw bytes."""
        logger.debug(f"Parsing {self.protocol_type} message")
        return {"protocol": self.protocol_type.value, "data": data.hex()}

    def encode_message(self, data: dict[str, Any]) -> bytes:
        """Encode a protocol message to raw bytes."""
        logger.debug(f"Encoding {self.protocol_type} message")
        return str(data).encode()
