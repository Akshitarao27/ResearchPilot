
from app.core.llm import get_chat_model


def generate_queries(
    original_query: str,
    num_queries: int = 4
) -> list[str]:
    """
    Generate alternative search queries using Gemini.
    """

    llm = get_chat_model()

    prompt = f"""
    You are an expert research assistant.

    Generate {num_queries} different search queries
    based on the user's original question.

    Each query should explore a different aspect
    of the original question.

    Original question:
    {original_query}

    Rules:
    - Generate exactly {num_queries} queries.
    - Each query must be on a separate line.
    - Do not include numbering or bullet points.
    - Do not provide explanations.
    """

    response = llm.invoke(prompt)

    queries = [
        line.strip()
        for line in response.content.split("\n")
        if line.strip()
    ]

    return [original_query] + queries[:num_queries]
