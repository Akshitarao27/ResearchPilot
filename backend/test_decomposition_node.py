
from app.graph.nodes import decompose_research_query

initial_state = {
    "query": "What are the candidate's AI skills, projects and experience?",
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

result = decompose_research_query(initial_state)

print("\n========== QUERY DECOMPOSITION TEST ==========\n")

print("ORIGINAL QUESTION:")
print(initial_state["query"])

print("\nGENERATED SUBQUERIES:")

for index, query in enumerate(result["subqueries"], start=1):
    print(f"{index}. {query}")
