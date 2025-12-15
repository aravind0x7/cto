"""Vulnerability definitions and database."""

import logging
from dataclasses import dataclass
from enum import Enum

logger = logging.getLogger(__name__)


class SeverityLevel(str, Enum):
    """Vulnerability severity levels."""

    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


@dataclass
class Vulnerability:
    """Definition of a single vulnerability."""

    id: str
    name: str
    description: str
    severity: SeverityLevel
    cve: str | None = None
    affected_protocols: list[str] | None = None
    remediation: str | None = None


class VulnerabilityDatabase:
    """Database of known OT vulnerabilities."""

    def __init__(self) -> None:
        """Initialize the vulnerability database."""
        self.vulnerabilities: dict[str, Vulnerability] = {}
        self._load_default_vulnerabilities()

    def _load_default_vulnerabilities(self) -> None:
        """Load default vulnerability definitions."""
        logger.info("Loading default vulnerability definitions")
        # Placeholder vulnerabilities
        self.vulnerabilities["vuln_001"] = Vulnerability(
            id="vuln_001",
            name="Unencrypted Protocol Communication",
            description="Communication protocol does not use encryption",
            severity=SeverityLevel.HIGH,
            affected_protocols=["modbus", "profinet"],
        )
        self.vulnerabilities["vuln_002"] = Vulnerability(
            id="vuln_002",
            name="Default Credentials",
            description="Device uses default/hardcoded credentials",
            severity=SeverityLevel.CRITICAL,
        )

    def get_vulnerability(self, vuln_id: str) -> Vulnerability | None:
        """Get a vulnerability by ID."""
        return self.vulnerabilities.get(vuln_id)

    def list_vulnerabilities(self) -> list[Vulnerability]:
        """List all vulnerabilities."""
        return list(self.vulnerabilities.values())

    def get_by_severity(self, severity: SeverityLevel) -> list[Vulnerability]:
        """Get vulnerabilities filtered by severity level."""
        return [v for v in self.vulnerabilities.values() if v.severity == severity]
