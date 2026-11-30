
from app.retrieval.hybrid_search import hybrid_search


results = hybrid_search(
    query="React FastAPI MongoDB",
    document_id="611fb235-d814-4152-a0ae-9a75b4831358",
    n_results=3
)

print("\nHYBRID SEARCH RESULTS")

for index, result in enumerate(results, start=1):

    print(f"\nResult {index}")
    print("Text:", result["text"])
    print("Metadata:", result["metadata"])
    print("RRF Score:", result["rrf_score"])
