


from app.graph.nodes import retrieve_documents, grade_retrieved_documents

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

# First node: Retrieve documents
retrieval_result = retrieve_documents(state)
state.update(retrieval_result)

# Second node: Grade retrieved documents
grading_result = grade_retrieved_documents(state)

print("\nRELEVANCE GRADING NODE TEST\n")
print("Retrieved documents:", len(state["documents"]))
print("Relevant documents:", len(grading_result["relevant_documents"]))

for index, document in enumerate(
    grading_result["relevant_documents"], start=1
):
    print(f"\nRelevant Document {index}:")
    print(document["text"][:200])
