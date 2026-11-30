
from app.retrieval.relevance_grader import grade_documents


query = "What AI technologies does the candidate know?"


documents = [
    {
        "text": "The candidate has experience with RAG, LangChain, LLMs and ChromaDB.",
        "metadata": {"chunk_index": 0}
    },
    {
        "text": "The candidate developed a web application using React and MongoDB.",
        "metadata": {"chunk_index": 1}
    },
    {
        "text": "The candidate worked on machine learning and natural language processing projects.",
        "metadata": {"chunk_index": 2}
    },
    {
        "text": "The candidate secured 96.4 percentile in JEE Main.",
        "metadata": {"chunk_index": 3}
    }
]


results = grade_documents(
    query=query,
    documents=documents
)


print("\nRELEVANCE GRADING RESULTS\n")

for index, result in enumerate(results, start=1):
    print(f"{index}. {result['text']}")
