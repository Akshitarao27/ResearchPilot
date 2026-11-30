
from app.retrieval.bm25_store import search_bm25

results = search_bm25(
    query="React FastAPI MongoDB",
    document_id="611fb235-d814-4152-a0ae-9a75b4831358",
    n_results=3
)

print("\nBM25 Search Results")
print("=" * 50)

for index, result in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Text:", result["text"])
    print("Page:", result["metadata"]["page_number"])
    print("BM25 Score:", result["score"])
