import asyncio
import json
from pathlib import Path

import pytest

from applied_ai_engineering.evaluation import (
    IncidentResult,
    deterministic_fake_provider,
    evaluate_incidents,
)

CASES_PATH = Path(__file__).parent.parent / "evals" / "incidents_dev.json"


async def successful_provider(prompt: str) -> str:
    data = json.loads(prompt)
    service = data["service"]

    if service == "checkout":
        return "database"
    if service == "authentication":
        return "deployment"
    if service == "payment":
        return "dependency"
    if service == "search":
        return "resource_exhaustion"
    if service == "inventory":
        return "insufficient_evidence"

    return "unexpected"


async def incorrect_provider(prompt: str) -> str:
    return "incorrect_prediction"


async def checking_provider(prompt: str) -> str:
    data = json.loads(prompt)

    assert "expected_label" not in data
    assert "expected_evidence_ids" not in data
    assert "label_reason" not in data

    return "database"


def test_evaluate_mixed_predictions():
    cases = json.loads(CASES_PATH.read_text())[:5]
    result = asyncio.run(evaluate_incidents(cases, deterministic_fake_provider))
    assert result == IncidentResult(total=5, correct=3, accuracy=0.6)


def test_evaluate_all_correct():
    cases = json.loads(CASES_PATH.read_text())[:5]
    result = asyncio.run(evaluate_incidents(cases, successful_provider))
    assert result == IncidentResult(total=5, correct=5, accuracy=1)


def test_evaluate_all_incorrect():
    cases = json.loads(CASES_PATH.read_text())[:5]
    result = asyncio.run(evaluate_incidents(cases, incorrect_provider))
    assert result == IncidentResult(total=5, correct=0, accuracy=0)


def test_reject_empty_dataset():
    with pytest.raises(ValueError, match="cases cannot be empty"):
        asyncio.run(evaluate_incidents({}, deterministic_fake_provider))


def test_prevent_label_leakage():
    cases = json.loads(CASES_PATH.read_text())[:5]
    result = asyncio.run(evaluate_incidents(cases, checking_provider))
    assert result == IncidentResult(total=5, correct=1, accuracy=0.2)
