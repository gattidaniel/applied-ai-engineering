import json
from dataclasses import dataclass


@dataclass
class IncidentEvent:
    incident_id: str
    service: str
    severity: str
    description: str


REQUIRED_FIELDS = [
    "incident_id",
    "service",
    "severity",
    "description",
]


ALLOWED_SEVERITIES = [
    "low",
    "medium",
    "high",
    "critical",
]


def parse_incident(raw: str) -> IncidentEvent:
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as error:
        raise ValueError("Invalid JSON") from error

    if not isinstance(data, dict):
        raise TypeError("Expected a JSON object")

    for field in REQUIRED_FIELDS:
        if field not in data:
            raise ValueError(f"Missing required field: {field}")

        value = data[field]

        if not isinstance(value, str):
            raise TypeError(f"{field} must be a string")

        if not value.strip():
            raise ValueError(f"{field} cannot be empty")

    if data["severity"] not in ALLOWED_SEVERITIES:
        raise ValueError(
            f"Invalid severity. Expected one of: {sorted(ALLOWED_SEVERITIES)}"
        )

    return IncidentEvent(
        incident_id=data["incident_id"],
        service=data["service"],
        severity=data["severity"],
        description=data["description"],
    )
