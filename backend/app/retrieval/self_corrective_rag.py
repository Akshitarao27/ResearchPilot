
from app.retrieval.hybrid_search import hybrid_search
from app.retrieval.relevance_grader import grade_documents
from app.retrieval.query_rewriter import rewrite_query


def self_corrective_search(
    original_query: str,
    document_id: str | None = None,
    n_results: int = 5
):

    if not original_query.strip():
        raise ValueError("Query cannot be empty.")

    # Step 1: Search using the original query
    retrieved_documents = hybrid_search(
        query=original_query,
        document_id=document_id,
        n_results=n_results
    )

    # Step 2: Grade retrieved documents
    relevant_documents = grade_documents(
        query=original_query,
        documents=retrieved_documents
    )

    # Step 3: Check whether relevant documents exist
    if relevant_documents:
        return {
            "query": original_query,
            "retried": False,
            "results": relevant_documents
        }

    # Step 4: Rewrite the query if no relevant documents exist
    rewritten_query = rewrite_query(original_query)

    # Step 5: Retry retrieval using the rewritten query
    retrieved_documents = hybrid_search(
        query=rewritten_query,
        document_id=document_id,
        n_results=n_results
    )

    # Step 6: Grade the new retrieved documents
    relevant_documents = grade_documents(
        query=rewritten_query,
        documents=retrieved_documents
    )

    # Step 7: Return the final relevant documents
    return {
        "query": original_query,
        "rewritten_query": rewritten_query,
        "retried": True,
        "results": relevant_documents
    }
