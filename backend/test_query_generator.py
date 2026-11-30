
from app.retrieval.query_generator import generate_queries


queries = generate_queries(
    original_query="What are the technical skills in this resume?"
)

print("\nGENERATED SEARCH QUERIES:\n")

for index, query in enumerate(queries, start=1):
    print(f"{index}. {query}")
