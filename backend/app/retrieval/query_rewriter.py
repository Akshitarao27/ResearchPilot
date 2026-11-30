
from app.core.llm import get_chat_model


def rewrite_query(original_query: str) -> str:

    if not original_query.strip():
        raise ValueError("Query cannot be empty.")

    llm = get_chat_model()

    prompt = f"""
    You are an expert search query optimizer.

    Rewrite the user's question to improve document retrieval.

    Original question:
    {original_query}

    Rules:
    - Preserve the original meaning and intent.
    - Use clear and specific search terms.
    - Include relevant technical keywords where appropriate.
    - Do not answer the question.
    - Return only the rewritten question.
    """

    response = llm.invoke(prompt)

    rewritten_query = response.content.strip()

    return rewritten_query
