from app.graph.state import ResearchState

from app.retrieval.relevance_grader import grade_documents
from app.retrieval.context_builder import build_context
from app.generation.answer_generator import generate_answer
from app.generation.citation_builder import build_citations
from app.retrieval.query_rewriter import rewrite_query
from app.retrieval.query_decomposer import decompose_query
from app.retrieval.hybrid_search import (
    hybrid_search,
    reciprocal_rank_fusion_multiple
)
from app.retrieval.reranker import rerank_documents


def retrieve_documents(state: ResearchState) -> dict:
    original_query = state["query"]
    document_id = state["document_id"]
    subqueries = state["subqueries"]

    all_rankings = []

    # Search separately for every subquery
    for query in subqueries:
        results = hybrid_search(
            query=query,
            document_id=document_id,
            n_results=10
        )

        all_rankings.append(results)

    # Combine all rankings using RRF
    fused_results = reciprocal_rank_fusion_multiple(
        rankings=all_rankings
    )

    # Rerank results using the original question
    reranked_results = rerank_documents(
        query=original_query,
        documents=fused_results,
        top_n=5
    )

    return {
        "documents": reranked_results
    }


def grade_retrieved_documents(state: ResearchState) -> dict:
    query = state["query"]
    documents = state["documents"]

    relevant_documents = grade_documents(
        query=query,
        documents=documents
    )

    return {
        "relevant_documents": relevant_documents
    }


def build_research_context(state: ResearchState) -> dict:
    relevant_documents = state["relevant_documents"]

    context = build_context(relevant_documents)

    return {
        "context": context
    }


def generate_research_answer(state: ResearchState) -> dict:
    query = state["query"]
    context = state["context"]
    documents = state["relevant_documents"]
    chat_history = state.get("chat_history", [])

    result = generate_answer(
        query=query,
        context=context,
        documents=documents,
        chat_history=chat_history
    )

    citations = result["citations"]

    return {
        "answer": result["answer"],
        "citations": citations,
        "total_sources": len(citations)
    }


def rewrite_and_retry(state: ResearchState) -> dict:
    rewritten_query = rewrite_query(state["query"])

    documents = hybrid_search(
        query=rewritten_query,
        document_id=state["document_id"],
        n_results=10
    )

    relevant_documents = grade_documents(
        query=rewritten_query,
        documents=documents
    )

    return {
        "documents": documents,
        "relevant_documents": relevant_documents,
        "retry_performed": True
    }


def decompose_research_query(state: ResearchState) -> dict:
    # Get the original question
    original_query = state["query"]

    # Break it into smaller questions
    subqueries = decompose_query(
        original_query=original_query,
        num_subqueries=3
    )

    # Return the generated questions
    return {
        "subqueries": subqueries
    }