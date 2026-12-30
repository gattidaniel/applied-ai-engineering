import asyncio
from time import perf_counter

import pytest

from applied_ai_engineering.inference import run_batch_inference, run_inference


async def failing_provider(prompt: str) -> str:
    raise RuntimeError("Provider unavailable")


async def slow_provider(prompt: str) -> str:
    await asyncio.sleep(0.2)
    return "Database timeout"


def test_batch_concurrency_limit():
    active_requests = 0
    peak_concurrency = 0
    total_requests = 0

    async def counting_provider(prompt: str) -> str:
        nonlocal active_requests, peak_concurrency, total_requests

        active_requests += 1
        total_requests += 1

        peak_concurrency = max(peak_concurrency, active_requests)

        try:
            await asyncio.sleep(0.05)
            return prompt
        finally:
            active_requests -= 1

    prompts = [
        "Investigate checkout failures",
        "Investigate authentication errors",
        "Investigate search latency",
        "Investigate database connections",
        "Investigate payment failures",
        "Investigate inventory inconsistencies",
    ]
    assert asyncio.run(run_batch_inference(prompts, counting_provider, 2, 5)) == prompts
    assert active_requests == 0
    assert total_requests == 6
    assert peak_concurrency == 2


async def successful_provider(prompt: str) -> str:
    return prompt


async def successful_provider_with_delay(prompt: str) -> str:
    await asyncio.sleep(0.2)
    return prompt


def test_batch_success():
    assert asyncio.run(
        run_batch_inference(["OK", "OK2"], successful_provider, 2, 5)
    ) == ["OK", "OK2"]


def test_batch_empty():
    assert asyncio.run(run_batch_inference([], successful_provider, 2, 5)) == []


def test_performance_experiment():
    start = perf_counter()
    prompts = [
        "Investigate checkout failures",
        "Investigate authentication errors",
        "Investigate search latency",
        "Investigate database connections",
        "Investigate payment failures",
        "Investigate inventory inconsistencies",
    ]
    assert (
        asyncio.run(run_batch_inference(prompts, successful_provider_with_delay, 6, 5))
        == prompts
    )
    end = perf_counter()
    print(f"Performance: {end - start:.3f}s")


@pytest.mark.parametrize("concurrent", [0, -1])
def test_batch_invalid_concurrency(concurrent):
    with pytest.raises(ValueError, match="max_concurrency cannot be 0 or less"):
        asyncio.run(run_batch_inference(["Test"], successful_provider, concurrent, 5))


def test_batch_invalid_timeout():
    with pytest.raises(ValueError, match="timeout cannot be 0 or less"):
        asyncio.run(run_batch_inference(["Test"], successful_provider, 1, 0))


def test_batch_timeout():
    with pytest.raises(TimeoutError):
        asyncio.run(run_batch_inference(["Test"], slow_provider, 1, 0.1))


def test_batch_provider_failure():
    with pytest.raises(RuntimeError, match="Provider unavailable"):
        asyncio.run(run_batch_inference(["Test"], failing_provider, 1, 1))


def test_successful_inference():
    assert asyncio.run(run_inference("Prompt", successful_provider, 5)) == "Prompt"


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
