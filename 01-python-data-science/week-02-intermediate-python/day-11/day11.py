"""AI/ML Course - Day 11 Mini Project 11: RAG Document Chunk Ranker.

Simulates how a RAG pipeline filters low-similarity chunks,
ranks top matches using sorted(..., key=lambda ...), and formats context.
"""


def main() -> None:
    retrieved_chunks = [
        {"id": "c1", "source": "hr_policy.pdf", "text": "  Employees get 18 paid leaves per year. ", "score": 0.91},
        {"id": "c2", "source": "cafeteria.pdf", "text": " Lunch is served from 1 PM to 2 PM. ", "score": 0.42},
        {"id": "c3", "source": "hr_policy.pdf", "text": " Remote work requires manager approval. ", "score": 0.84},
        {"id": "c4", "source": "onboarding.pdf", "text": " Laptop setup takes 1 business day. ", "score": 0.67},
        {"id": "c5", "source": "leave_faq.pdf", "text": " Unused leaves can carry forward up to 5 days. ", "score": 0.88},
    ]

    min_similarity = 0.75

    # 1. Filter relevant chunks above threshold
    relevant = list(filter(lambda c: c["score"] >= min_similarity, retrieved_chunks))
    
    # 2. Sort by similarity score (highest first)
    ranked = sorted(relevant, key=lambda c: c["score"], reverse=True)

    # 3. Clean & format top-k context strings using map
    formatted = list(
        map(lambda c: f"[{c['source']} | score={c['score']:.2f}] {c['text'].strip()}", ranked)
    )

    print("===== RAG Top Retrieved Context =====")
    for idx, line in enumerate(formatted, start=1):
        print(f"{idx}. {line}")


if __name__ == "__main__":
    main()
