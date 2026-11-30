
from app.retrieval.query_rewriter import rewrite_query

original_query = "Tell me about AI stuff in this paper."

rewritten_query = rewrite_query(original_query)

print("\n========== QUERY REWRITING TEST ==========\n")

print("ORIGINAL QUERY:")
print(original_query)

print("\nREWRITTEN QUERY:")
print(rewritten_query)
