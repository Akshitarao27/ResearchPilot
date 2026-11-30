
from app.retrieval.context_builder import build_context


documents = [
    {
        "text": "The candidate has experience with RAG, LangChain and ChromaDB.",
        "metadata": {
            "page_number": 1,
            "chunk_index": 0
        }
    },
    {
        "text": "The candidate knows Python, LLMs and MCP.",
        "metadata": {
            "page_number": 1,
            "chunk_index": 1
        }
    },
    {
        "text": "The candidate developed an agentic AI career application.",
        "metadata": {
            "page_number": 2,
            "chunk_index": 0
        }
    }
]


context = build_context(documents)


print("\nGENERATED CONTEXT\n")
print(context)
