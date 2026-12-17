"""Token cost estimation helpers."""


def estimate_token_cost(tokens: int, price_per_1k: float = 0.002) -> float:
    """Calculate USD cost for a given token count."""
    return (tokens / 1000) * price_per_1k
