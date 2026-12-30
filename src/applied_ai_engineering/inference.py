import asyncio
from collections.abc import Awaitable, Callable

InferenceProvider = Callable[[str], Awaitable[str]]


async def fake_provider(prompt: str) -> str:
    await asyncio.sleep(0.1)
    return "Possible database connection failure"


async def run_batch_inference(
    prompts: list[str],
    provider: InferenceProvider,
    max_concurrency: int = 3,
    timeout_seconds: float = 5.0,
) -> list[str]:
    # Invalid concurrency Raise ValueError for zero or negative values
    if max_concurrency <= 0:
        raise ValueError("max_concurrency cannot be 0 or less")

    # Invalid timeout Raise ValueError for zero or negative values
    if timeout_seconds <= 0:
        raise ValueError("timeout cannot be 0 or less")

    if len(prompts) == 0:
        return []

    sem = asyncio.Semaphore(max_concurrency)

    async def process_prompt(prompt: str) -> str:
        # Acquire the shared semaphore.
        async with sem:
            # Execute run_inference and return its result.
            return await run_inference(
                prompt=prompt,
                provider=provider,
                timeout_seconds=timeout_seconds,
            )

    # Create a list of coroutines, one per prompt.
    tasks = []
    for prompt in prompts:
        tasks.append(process_prompt(prompt))

    # TODO: Execute them concurrently using gather.
    results = await asyncio.gather(*tasks)

    # TODO: Return the results.
    return results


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
