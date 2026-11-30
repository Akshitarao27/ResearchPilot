
from app.generation.citation_builder import build_citations


documents = [
    {
        "text": "The candidate has experience with RAG, LangChain and ChromaDB.",
        "metadata": {
            "document_id": "resume_123",
            "page_number": 1,
            "chunk_index": 0
        }
    },
    {
        "text": "The candidate knows Python, LLMs and MCP.",
        "metadata": {
            "document_id": "resume_123",
            "page_number": 1,
            "chunk_index": 1
        }
    }
]


citations = build_citations(documents)


print("\nSOURCE CITATIONS\n")

for citation in citations:
    print(f"\nSource ID: {citation['source_id']}")
    print(f"Page: {citation['page_number']}")
    print(f"Chunk: {citation['chunk_index']}")
    print(f"Content: {citation['text']}")

