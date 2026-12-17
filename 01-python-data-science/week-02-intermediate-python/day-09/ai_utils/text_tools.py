"""Text preprocessing helpers for LLM prompts."""


def clean_prompt(text: str) -> str:
    """Collapse extra whitespace and strip edges."""
    return " ".join(text.strip().split())


def count_words(text: str) -> int:
    """Return word count of a string."""
    cleaned = clean_prompt(text)
    return len(cleaned.split()) if cleaned else 0
