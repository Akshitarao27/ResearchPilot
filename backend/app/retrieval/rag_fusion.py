
from app.retrieval.query_generator import generate_queries

from app.retrieval.hybrid_search import (
    hybrid_search,
    reciprocal_rank_fusion_multiple
)

from app.retrieval.reranker import rerank_documents


def rag_fusion_search(
    original_query: str,
    document_id: str | None = None,
    n_results: int = 5,
    candidate_k: int = 10
):
    # 1. Generate multiple search queries
    queries = generate_queries(original_query)

    # 2. Retrieve candidate chunks for every query
    all_rankings = []

    for query in queries:
        results = hybrid_search(
            query=query,
            document_id=document_id,
            n_results=candidate_k
        )

        all_rankings.append(results)

    # 3. Combine rankings using RRF
    fused_results = reciprocal_rank_fusion_multiple(
        rankings=all_rankings
    )

    # 4. Rerank fused results using Cross-Encoder
    reranked_results = rerank_documents(
        query=original_query,
        documents=fused_results,
        top_n=n_results
    )

    # 5. Return the final ranked results
    return reranked_results


