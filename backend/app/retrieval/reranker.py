
from sentence_transformers import CrossEncoder


# 1. Load the Cross-Encoder model
reranker_model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


# 2. Rerank retrieved chunks
def rerank_documents(
    query: str,
    documents: list[dict],
    top_n: int = 5
):
    """
    Rerank retrieved documents using a Cross-Encoder.
    """

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if not documents:
        return []

    # 3. Create query-document pairs
    pairs = [
        (query, document["text"])
        for document in documents
    ]

    # 4. Calculate relevance scores
    scores = reranker_model.predict(pairs)

    # 5. Attach scores to documents
    reranked_results = []

    for document, score in zip(documents, scores):

        reranked_results.append({
            **document,
            "rerank_score": float(score)
        })

    # 6. Sort by relevance score
    reranked_results.sort(
        key=lambda item: item["rerank_score"],
        reverse=True
    )

    # 7. Return top-ranked documents
    return reranked_results[:top_n]
