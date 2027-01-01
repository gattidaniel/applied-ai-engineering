import json
from dataclasses import dataclass

from applied_ai_engineering.inference import (
    InferenceProvider,
    run_inference,
)


@dataclass
class IncidentResult:
    total: int
    correct: int
    accuracy: float


async def deterministic_fake_provider(prompt: str) -> str:
    data = json.loads(prompt)
    service = data["service"]

    if service == "checkout":
        return "database"
    if service == "authentication":
        return "deployment"
    if service == "payment":
        return "dependency"
    if service == "search":
        return "database"
    if service == "inventory":
        return "deployment"

    return "unexpected"


async def evaluate_incidents(
    cases: list[dict],
    provider: InferenceProvider,
) -> IncidentResult:
    if not cases:
        raise ValueError("cases cannot be empty")

    correct = 0

    for case in cases:
        prompt = json.dumps(case["input"])

        prediction = await run_inference(
            prompt,
            provider,
            timeout_seconds=5.0,
        )

        if prediction == case["expected_label"]:
            correct += 1

    return IncidentResult(
        total=len(cases),
        correct=correct,
        accuracy=correct / len(cases),
    )
