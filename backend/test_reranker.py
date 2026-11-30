
from app.retrieval.reranker import rerank_documents


# 1. Original user query
query = "What technical skills does the candidate have?"


# 2. Sample retrieved documents
documents = [
    {
        "text": "The candidate knows Python, Java, React, FastAPI and MongoDB.",
        "metadata": {"chunk_index": 0}
    },
    {
        "text": "The candidate secured 96.4 percentile in JEE Main.",
        "metadata": {"chunk_index": 1}
    },
    {
        "text": "The candidate has experience with RAG, LLMs, LangChain and ChromaDB.",
        "metadata": {"chunk_index": 2}
    },
    {
        "text": "The candidate developed an expense tracker using React and MongoDB.",
        "metadata": {"chunk_index": 3}
    }
]


# 3. Rerank documents
results = rerank_documents(
    query=query,
    documents=documents,
    top_n=4
)


# 4. Display results
print("\nCROSS-ENCODER RERANKING RESULTS\n")

for index, result in enumerate(results, start=1):

    print(f"\nRank: {index}")
    print("Text:", result["text"])
    print("Reranking Score:", result["rerank_score"])
