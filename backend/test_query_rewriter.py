
from app.retrieval.query_rewriter import rewrite_query


query = "Tell me about AI stuff in this paper."


rewritten_query = rewrite_query(query)


print("\nQUERY REWRITING RESULTS\n")

print("Original Query:")
print(query)

print("\nRewritten Query:")
print(rewritten_query)
