
from app.retrieval.rag_fusion import rag_fusion_search
from app.retrieval.relevance_grader import grade_documents
from app.retrieval.self_corrective_rag import self_corrective_search

from app.retrieval.context_builder import build_context
from app.generation.answer_generator import generate_answer


def run_rag_pipeline(
    query: str,
    document_id: str | None = None,
    top_k: int = 5
) -> dict:

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    # Step 1: Retrieve and rerank documents using RAG Fusion
    retrieved_documents = rag_fusion_search(
        original_query=query,
        document_id=document_id,
        n_results=top_k
    )

    # Step 2: Check whether retrieved documents are relevant
    relevant_documents = grade_documents(
        query=query,
        documents=retrieved_documents
    )

    # Step 3: If no relevant documents are found,
    # use Self-Corrective RAG
    retry_performed = False

    if not relevant_documents:
        correction_result = self_corrective_search(
            original_query=query,
            document_id=document_id,
            n_results=top_k
        )

        relevant_documents = correction_result["results"]
        retry_performed = correction_result["retried"]

    # Step 4: Build context from relevant documents
    context = build_context(relevant_documents)

    # Step 5: Generate answer and source citations
    result = generate_answer(
        query=query,
        context=context,
        documents=relevant_documents
    )

    return {
        "query": query,
        "answer": result["answer"],
        "citations": result["citations"],
        "total_sources": len(result["citations"]),
        "retry_performed": retry_performed
    }
