
from app.retrieval.query_decomposer import decompose_query


query = """
Compare the technical skills, projects,
and AI experience mentioned in this resume.
"""

subqueries = decompose_query(
    original_query=query,
    num_subqueries=3
)

print("\nQUERY DECOMPOSITION RESULTS\n")

for index, subquery in enumerate(subqueries, start=1):
    print(f"{index}. {subquery}")
