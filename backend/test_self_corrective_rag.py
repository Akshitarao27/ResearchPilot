
from app.retrieval.self_corrective_rag import self_corrective_search


query = "Tell me about AI technologies in this resume."


results = self_corrective_search(
    original_query=query,
    document_id="611fb235-d814-4152-a0ae-9a75b4831358",
    n_results=5
)


print("\nSELF-CORRECTIVE RAG RESULTS\n")

print("Original Query:", results["query"])
print("Retry Performed:", results["retried"])

if results.get("rewritten_query"):
    print("Rewritten Query:", results["rewritten_query"])

print("\nRelevant Documents:\n")

for index, document in enumerate(results["results"], start=1):
    print(f"{index}. {document['text']}")
