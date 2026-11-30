
from app.retrieval.vector_store import store_chunks, search_chunks

# Sample document chunks
chunks = [
    {
        "text": "Artificial intelligence is transforming healthcare through disease prediction and medical image analysis.",
        "page_number": 1,
        "chunk_index": 0
    },
    {
        "text": "Machine learning algorithms help doctors detect cancer using medical imaging.",
        "page_number": 2,
        "chunk_index": 1
    },
    {
        "text": "Renewable energy sources include solar power, wind energy and hydropower.",
        "page_number": 3,
        "chunk_index": 2
    }
]

# Store chunks in ChromaDB
storage_result = store_chunks(
    chunks=chunks,
    document_id="test_paper_001"
)

print("\nStorage Result:")
print(storage_result)


# Search for relevant chunks
results = search_chunks(
    query="How is AI used in medical diagnosis?",
    document_id="test_paper_001",
    n_results=2
)

print("\nRetrieved Chunks:")

for document, metadata, distance in zip(
    results["documents"][0],
    results["metadatas"][0],
    results["distances"][0]
):
    print("\nText:", document)
    print("Metadata:", metadata)
    print("Cosine Distance:", distance)
