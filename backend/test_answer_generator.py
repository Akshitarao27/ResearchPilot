
from app.generation.answer_generator import generate_answer
from app.retrieval.context_builder import build_context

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

query = "What AI technologies does the candidate know?"

context = build_context(documents)

result = generate_answer(
    query=query,
    context=context,
    documents=documents
)

print("\nGENERATED ANSWER\n")
print(result["answer"])

print("\nSOURCE CITATIONS\n")
for citation in result["citations"]:
    print(
        f"Source {citation['source_id']} - "
        f"Page {citation['page_number']}, "
        f"Chunk {citation['chunk_index']}"
    )