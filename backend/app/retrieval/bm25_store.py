
import re

from rank_bm25 import BM25Okapi

from app.retrieval.vector_store import collection


def tokenize(text: str) -> list[str]:
    """
    Convert text into lowercase tokens.
    """
    return re.findall(r"\b\w+\b", text.lower())


def search_bm25(
    query: str,
    document_id: str | None = None,
    n_results: int = 5
):
    """
    Retrieve relevant document chunks using BM25.
    """

    if not query.strip():
        raise ValueError("Search query cannot be empty.")

    if n_results < 1:
        raise ValueError("n_results must be at least 1.")

    # 1. Filter by document ID if provided
    filters = (
        {"document_id": document_id}
        if document_id
        else None
    )

    # 2. Fetch original text chunks from ChromaDB
    stored_data = collection.get(
        where=filters,
        include=["documents", "metadatas"]
    )

    documents = stored_data["documents"]
    metadatas = stored_data["metadatas"]

    if not documents:
        return []

    # 3. Tokenize all document chunks
    tokenized_documents = [
        tokenize(document)
        for document in documents
    ]

    # 4. Build BM25 index
    bm25 = BM25Okapi(tokenized_documents)

    # 5. Tokenize user query
    tokenized_query = tokenize(query)

    # 6. Calculate BM25 scores
    scores = bm25.get_scores(tokenized_query)

    # 7. Rank chunks by relevance score
    ranked_indices = sorted(
        range(len(scores)),
        key=lambda index: scores[index],
        reverse=True
    )

    # 8. Return top results
    results = []

    for index in ranked_indices[:n_results]:

        if scores[index] <= 0:
            continue

        results.append({
            "text": documents[index],
            "metadata": metadatas[index],
            "score": float(scores[index])
        })

    return results
