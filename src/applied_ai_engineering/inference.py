import asyncio
from collections.abc import Awaitable, Callable

InferenceProvider = Callable[[str], Awaitable[str]]


async def fake_provider(prompt: str) -> str:
    await asyncio.sleep(0.1)
    return "Possible database connection failure"


async def run_inference(
    prompt: str,
    provider: InferenceProvider,
    timeout_seconds: float = 5.0,
) -> str:
    # 1. Reject empty or whitespace-only prompts with ValueError.
    if not prompt.strip():
        raise ValueError("prompt cannot be empty or whitespace-only")

    # 2. Reject timeouts less than or equal to zero with ValueError.
    if timeout_seconds <= 0:
        raise ValueError("timeout cannot be 0 or less")

    # 3. Execute the provided asynchronous inference function.
    result = await asyncio.wait_for(
        provider(prompt),
        timeout=timeout_seconds,
    )

    # 4. Return its response when it succeeds.
    return result


async def main():
    response = await run_inference(
        prompt="Why is checkout failing?",
        provider=fake_provider,
        timeout_seconds=2,
    )

    print(response)
