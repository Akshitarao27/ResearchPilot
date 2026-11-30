from app.core.llm import get_chat_model


def grade_documents(
    query: str,
    documents: list[dict]
) -> list[dict]:

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if not documents:
        return []

    llm = get_chat_model()

    relevant_documents = []

    for document in documents:

        prompt = f"""
        You are an expert document relevance evaluator.

        User question:
        {query}

        Retrieved document:
        {document["text"]}

        Determine whether this document contains
        information relevant to answering the question.

        Return ONLY one word:
        YES or NO.
        """

        response = llm.invoke(prompt)

        decision = response.content.strip().upper()

        if decision.startswith("YES"):
            relevant_documents.append(document)

    return relevant_documents