import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")


def count_tokens(text: str) -> int:
    tokens = encoding.encode(text)
    return len(tokens)


def estimate_cost(
    input_tokens: int,
    output_tokens: int,
    input_price_per_million: float,
    output_price_per_million: float,
) -> float:
    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("tokens must be positive")

    if input_price_per_million < 0 or output_price_per_million < 0:
        raise ValueError("prices must be positive")

    return (
        input_tokens * input_price_per_million / 1000000
        + output_tokens * output_price_per_million / 1000000
    )
