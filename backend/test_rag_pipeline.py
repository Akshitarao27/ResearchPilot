
from app.generation.rag_pipeline import run_rag_pipeline

DOCUMENT_ID = "611fb235-d814-4152-a0ae-9a75b4831358"

query = "What AI technologies and frameworks does the candidate know?"

result = run_rag_pipeline(
    query=query,
    document_id=DOCUMENT_ID,
    top_k=5
)

print("\n========== RESEARCHPILOT RESULT ==========\n")

print("QUESTION:")
print(result["query"])

print("\nGENERATED ANSWER:")
print(result["answer"])

print("\nSOURCE CITATIONS:")
for citation in result["citations"]:
    print(
        f"Source {citation['source_id']} | "
        f"Page {citation['page_number']} | "
        f"Chunk {citation['chunk_index']}"
    )

print("\nTOTAL SOURCES:", result["total_sources"])
print("RETRY PERFORMED:", result["retry_performed"])
