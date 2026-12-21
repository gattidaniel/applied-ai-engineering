import json
import re

import pytest

from applied_ai_engineering.events import IncidentEvent, parse_incident


def test_parse_valid_incident():
    json_ok = '{ "incident_id": "INC-001", "service": "payment-api", "severity": "critical", "description": "Database connection timeout"}'
    assert parse_incident(json_ok) == IncidentEvent(
        incident_id="INC-001",
        service="payment-api",
        severity="critical",
        description="Database connection timeout",
    )


def test_reject_invalid_json():
    json_invalid = '{ "incident_id" "INC-001"}'
    with pytest.raises(ValueError, match="Invalid JSON"):
        parse_incident(json_invalid)


def test_reject_missing_field():
    json_missing_field = (
        '{ "incident_id": "INC-001", "service": "payment-api", "severity": "critical"}'
    )
    with pytest.raises(ValueError, match="Missing required field"):
        parse_incident(json_missing_field)


@pytest.mark.parametrize("service", ["", " ", "   ", "\t", "\n"])
def test_reject_empty_service(service):
    incident = {
        "incident_id": "INC-001",
        "service": service,
        "severity": "critical",
        "description": "Database connection timeout",
    }

    with pytest.raises(ValueError, match="service cannot be empty"):
        parse_incident(json.dumps(incident))


def test_reject_invalid_severity():
    json_invalid_severity = '{ "incident_id": "INC-001", "service": "payment-api", "severity": "unknown", "description": "Database connection timeout"}'
    with pytest.raises(
        ValueError,
        match=re.escape(
            "Invalid severity. Expected one of: ['critical', 'high', 'low', 'medium']"
        ),
    ):
        parse_incident(json_invalid_severity)


def test_reject_invalid_integer():
    json_invalid_integer = '{ "incident_id": 123, "service": "payment-api", "severity": "critical", "description": "Database connection timeout"}'
    with pytest.raises(TypeError, match="incident_id must be a string"):
        parse_incident(json_invalid_integer)


def test_reject_invalid_field_type():
    json_invalid_integer = '{ "incident_id": "INC-001", "service": 45, "severity": "critical", "description": "Database connection timeout"}'
    with pytest.raises(TypeError, match="service must be a string"):
        parse_incident(json_invalid_integer)


def test_reject_non_object_json():
    json_invalid_integer = '""'
    with pytest.raises(TypeError, match="Expected a JSON object"):
        parse_incident(json_invalid_integer)
