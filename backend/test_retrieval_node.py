
from app.graph.nodes import retrieve_documents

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

result = retrieve_documents(state)

print("\nRETRIEVAL NODE TEST\n")
print("Retrieved documents:", len(result["documents"]))

for index, document in enumerate(result["documents"], start=1):
    print(f"\nDocument {index}:")
    print("Page:", document["metadata"]["page_number"])
    print("Content:", document["text"][:200])
