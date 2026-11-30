
from app.graph.nodes import (
    retrieve_documents,
    grade_retrieved_documents,
    build_research_context,
    generate_research_answer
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

# Node 1: Retrieval
state.update(retrieve_documents(state))

# Node 2: Relevance grading
state.update(grade_retrieved_documents(state))

# Node 3: Context building
state.update(build_research_context(state))

# Node 4: Answer generation
result = generate_research_answer(state)

print("\nANSWER GENERATION NODE TEST\n")
print("ANSWER:\n")
print(result["answer"])

print("\nTOTAL SOURCES:", result["total_sources"])

print("\nCITATIONS:")
for citation in result["citations"]:
    print(
        f"Source {citation['source_id']} | "
        f"Page {citation['page_number']} | "
        f"Chunk {citation['chunk_index']}"
    )
