from app.core.llm import get_chat_model
from app.generation.citation_builder import build_citations


def generate_answer(
    query: str,
    context: str,
    documents: list[dict],
    chat_history: list[dict] = []
) -> dict:

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if not context.strip():
        raise ValueError("Context cannot be empty.")

    llm = get_chat_model()

    conversation_history = ""

    for message in chat_history:
        conversation_history += f"""
        Previous Question: {message.get("question", "")}
        Previous Answer: {message.get("answer", "")}
        """

    prompt = f"""
    You are ResearchPilot, an intelligent research assistant.

    Answer the user's current question using ONLY the
    information provided in the retrieved context.

    Previous Conversation:
    {conversation_history if conversation_history else "No previous conversation."}

    Current User Question:
    {query}

    Retrieved Context:
    {context}

    Instructions:
    - Answer clearly and accurately.
    - Use only information from the retrieved context
      for factual answers.
    - Use the previous conversation to understand
      follow-up questions and references.
    - Do not treat previous answers as a substitute
      for the retrieved context.
    - Do not invent facts or unsupported details.
    - If the retrieved context does not contain the answer,
      clearly say that the information is unavailable.
    - Organize the answer using bullet points
      wherever appropriate.

    Answer:
    """

    response = llm.invoke(prompt)

    answer = response.content.strip()

    citations = build_citations(documents)

    return {
        "answer": answer,
        "citations": citations
    }