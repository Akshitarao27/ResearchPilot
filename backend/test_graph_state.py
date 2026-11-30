from app.graph.state import ResearchState

initial_state: ResearchState = {
    "query": "What AI technologies are used in this resume?",
    "document_id": "resume_123",
    "documents": [],
    "relevant_documents": [],
    "context": "",
    "retry_performed": False,
    "answer": "",
    "citations": [],
    "total_sources": 0
}

print("\nRESEARCHPILOT GRAPH STATE\n")

for key, value in initial_state.items():
    print(f"{key}: {value}")