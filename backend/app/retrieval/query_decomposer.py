
from app.core.llm import get_chat_model


def decompose_query(
    original_query: str,
    num_subqueries: int = 3
) -> list[str]:

    if not original_query.strip():
        raise ValueError("Query cannot be empty.")

    llm = get_chat_model()

    prompt = f"""
    You are an expert research assistant.

    Break the user's complex question into
    {num_subqueries} smaller, independent questions.

    Original question:
    {original_query}

    Rules:
    - Generate exactly {num_subqueries} sub-questions.
    - Each question should focus on a different aspect.
    - Each question must be independently searchable.
    - Each question should preserve the original intent.
    - Return one question per line.
    - Do not include numbering or explanations.
    """

    response = llm.invoke(prompt)

    subqueries = [
        line.strip()
        for line in response.content.split("\n")
        if line.strip()
    ]

    return subqueries[:num_subqueries]
