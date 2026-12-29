import asyncio

import pytest

from applied_ai_engineering.inference import run_inference

# test_successful_inference   Returns the provider's response


async def failing_provider(prompt: str) -> str:
    raise RuntimeError("Provider unavailable")


async def slow_provider(prompt: str) -> str:
    await asyncio.sleep(0.2)
    return "Database timeout"


async def successful_provider(prompt: str) -> str:
    return "OK"


def test_successful_inference():
    assert asyncio.run(run_inference("Prompt", successful_provider, 5)) == "OK"


def test_reject_empty_prompt():
    with pytest.raises(ValueError, match="prompt cannot be empty or whitespace-only"):
        asyncio.run(run_inference("", successful_provider, 5))


def test_reject_whitespace_prompt():
    with pytest.raises(ValueError, match="prompt cannot be empty or whitespace-only"):
        asyncio.run(run_inference(" ", successful_provider, 5))


def test_reject_zero_timeout():
    with pytest.raises(ValueError, match="timeout cannot be 0 or less"):
        asyncio.run(run_inference("prompt", successful_provider, 0))


def test_reject_negative_timeout():
    with pytest.raises(ValueError, match="timeout cannot be 0 or less"):
        asyncio.run(run_inference("prompt", successful_provider, -1))


def test_inference_timeout():
    with pytest.raises(TimeoutError):
        asyncio.run(run_inference("prompt", slow_provider, 0.1))


def test_provider_failure():
    with pytest.raises(RuntimeError, match="Provider unavailable"):
        asyncio.run(run_inference("prompt", failing_provider, 0.1))
