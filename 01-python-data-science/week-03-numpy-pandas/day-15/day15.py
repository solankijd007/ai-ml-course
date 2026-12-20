"""AI/ML Course - Day 15 Mini Project 15: Mini Vector Search Engine with NumPy.

Demonstrates how RAG & Vector Databases find the most similar document
to a user query using NumPy dot product and cosine similarity.
"""

import numpy as np


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """Compute cosine similarity between two 1D vectors."""
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    if denom == 0:
        return 0.0
    return float(np.dot(a, b) / denom)


def main() -> None:
    # Simulated 4-dimensional embeddings: [Python, Finance, Cooking, AI/ML]
    documents = [
        {"title": "FastAPI & Python Guide", "vec": np.array([0.9, 0.1, 0.0, 0.7])},
        {"title": "Stock Market Basics", "vec": np.array([0.1, 0.95, 0.0, 0.2])},
        {"title": "Pasta Recipe", "vec": np.array([0.0, 0.0, 0.98, 0.0])},
        {"title": "Building RAG with LLMs", "vec": np.array([0.8, 0.1, 0.0, 0.95])},
    ]

    # User asks about "Python AI RAG"
    query_vec = np.array([0.85, 0.05, 0.0, 0.90])

    scored_docs = []
    for doc in documents:
        sim = cosine_similarity(query_vec, doc["vec"])
        scored_docs.append((doc["title"], sim))

    scored_docs.sort(key=lambda x: x[1], reverse=True)

    print("===== NumPy Vector Search Results =====")
    for rank, (title, score) in enumerate(scored_docs, start=1):
        print(f"{rank}. {title:<25} | Similarity: {score:.4f}")


if __name__ == "__main__":
    main()
