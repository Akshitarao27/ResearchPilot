
from app.graph.workflow import research_graph

initial_state = {
    "query": "What was the history of the Roman Empire?",
    "document_id": "611fb235-d814-4152-a0ae-9a75b4831358",
    "subqueries": [],
    "documents": [],
    "relevant_documents": [],
    "context": "",
    "retry_performed": False,
    "answer": "",
    "citations": [],
    "total_sources": 0
}

result = research_graph.invoke(initial_state)

print("\n========== LANGGRAPH WORKFLOW RESULT ==========\n")

print("QUESTION:")
print(result["query"])

print("\nANSWER:")
print(result["answer"])

print("\nTOTAL SOURCES:", result["total_sources"])
print("\nRETRY PERFORMED:", result["retry_performed"])
print("\nCITATIONS:")
for citation in result["citations"]:
    print(
        f"Source {citation['source_id']} | "
        f"Page {citation['page_number']} | "
        f"Chunk {citation['chunk_index']}"
    )
