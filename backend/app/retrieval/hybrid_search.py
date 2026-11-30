from app.retrieval.vector_store import search_chunks
from app.retrieval.bm25_store import search_bm25


def reciprocal_rank_fusion(
    vector_results: list[dict],
    bm25_results: list[dict],
    k: int = 60
):
    """
    Combine Vector Search and BM25 rankings using RRF.
    """

    fused_scores = {}
    chunk_data = {}

    # Process both retrieval result lists
    for results in [vector_results, bm25_results]:

        for rank, result in enumerate(results, start=1):

            metadata = result["metadata"]

            # Identify each chunk uniquely
            chunk_id = (
                metadata["document_id"],
                metadata["page_number"],
                metadata["chunk_index"]
            )

            # Calculate reciprocal rank score
            score = 1 / (k + rank)

            fused_scores[chunk_id] = (
                fused_scores.get(chunk_id, 0) + score
            )

            # Store original chunk information
            chunk_data[chunk_id] = {
                "text": result["text"],
                "metadata": metadata
            }

    # Sort chunks by combined RRF scores
    ranked_chunks = sorted(
        fused_scores,
        key=lambda chunk_id: fused_scores[chunk_id],
        reverse=True
    )

    # Prepare final results
    final_results = []

    for chunk_id in ranked_chunks:

        final_results.append({
            "text": chunk_data[chunk_id]["text"],
            "metadata": chunk_data[chunk_id]["metadata"],
            "rrf_score": fused_scores[chunk_id]
        })

    return final_results


def hybrid_search(
    query: str,
    document_id: str | None = None,
    n_results: int = 5
):
    """
    Perform Vector Search + BM25 Search,
    then combine their rankings using RRF.
    """

    # 1. Perform Vector Search
    vector_data = search_chunks(
        query=query,
        document_id=document_id,
        n_results=n_results
    )

    # 2. Convert Vector Search output into dictionaries
    vector_results = []

    for document, metadata, distance in zip(
        vector_data["documents"][0],
        vector_data["metadatas"][0],
        vector_data["distances"][0]
    ):
        vector_results.append({
            "text": document,
            "metadata": metadata,
            "distance": distance
        })

    # 3. Perform BM25 Keyword Search
    bm25_results = search_bm25(
        query=query,
        document_id=document_id,
        n_results=n_results
    )

    # 4. Combine rankings using RRF
    final_results = reciprocal_rank_fusion(
        vector_results=vector_results,
        bm25_results=bm25_results
    )

    # 5. Return top results
    return final_results[:n_results]


def reciprocal_rank_fusion_multiple(
    rankings: list[list[dict]],
    k: int = 60
):
    """
    Combine multiple query rankings using RRF.
    """

    fused_scores = {}
    chunk_data = {}

    # Process each query ranking
    for results in rankings:

        for rank, result in enumerate(results, start=1):

            metadata = result["metadata"]

            # Identify each chunk uniquely
            chunk_id = (
                metadata["document_id"],
                metadata["page_number"],
                metadata["chunk_index"]
            )

            # Calculate reciprocal rank score
            score = 1 / (k + rank)

            fused_scores[chunk_id] = (
                fused_scores.get(chunk_id, 0) + score
            )

            # Store original chunk information
            chunk_data[chunk_id] = {
                "text": result["text"],
                "metadata": metadata
            }

    # Sort by combined RRF score
    ranked_chunks = sorted(
        fused_scores,
        key=lambda chunk_id: fused_scores[chunk_id],
        reverse=True
    )

    # Prepare final results
    final_results = []

    for chunk_id in ranked_chunks:

        final_results.append({
            "text": chunk_data[chunk_id]["text"],
            "metadata": chunk_data[chunk_id]["metadata"],
            "rrf_score": fused_scores[chunk_id]
        })

    return final_results