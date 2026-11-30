
from app.graph.nodes import (
    retrieve_documents,
    grade_retrieved_documents,
    build_research_context
)

state = {
    "query": "What AI technologies and frameworks does the candidate know?",
    "document_id": "611fb235-d814-4152-a0ae-9a75b4831358",
    "documents": [],
    "relevant_documents": [],
    "context": "",
    "retry_performed": False,
    "answer": "",
    "citations": [],
    "total_sources": 0
}

# Node 1: Retrieve
state.update(retrieve_documents(state))

# Node 2: Grade
state.update(grade_retrieved_documents(state))

# Node 3: Build context
context_result = build_research_context(state)

print("\nCONTEXT BUILDING NODE TEST\n")
print(context_result["context"])
print("\nContext length:", len(context_result["context"]))
