
from app.retrieval.rag_fusion import rag_fusion_search


results = rag_fusion_search(
    original_query="What are the technical skills in this resume?",
    document_id="611fb235-d814-4152-a0ae-9a75b4831358",
    n_results=3
)

print("\nRAG FUSION RESULTS\n")

for index, result in enumerate(results, start=1):

    print(f"\nResult {index}")
    print("Text:", result["text"])
    print("Metadata:", result["metadata"])
    print("RRF Score:", result["rrf_score"])
