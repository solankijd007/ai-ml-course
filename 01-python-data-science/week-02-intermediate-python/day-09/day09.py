"""AI/ML Course - Day 9 Mini Project 09: Modular AI Prompt Inspector.

Demonstrates organizing code into a clean Python package (`ai_utils/`)
and importing modules in an entrypoint script (`day09.py`).
"""

from ai_utils import clean_prompt, count_words, estimate_token_cost


def main() -> None:
    print("===== Modular AI Prompt Inspector =====")
    raw = input("Enter a prompt to inspect: ")

    cleaned = clean_prompt(raw)
    words = count_words(cleaned)
    approx_tokens = int(words * 1.35)
    est_cost = estimate_token_cost(approx_tokens)

    print(f"Cleaned Prompt : {cleaned}")
    print(f"Word Count     : {words}")
    print(f"Approx Tokens  : {approx_tokens}")
    print(f"Estimated Cost : ${est_cost:.6f}")


if __name__ == "__main__":
    main()
