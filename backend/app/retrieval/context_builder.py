def build_context(documents: list[dict]) -> str:

    if not documents:
        return "No relevant information was found."

    context_parts = []

    for index, document in enumerate(documents, start=1):

        text = document["text"]

        metadata = document.get("metadata", {})

        page_number = metadata.get("page_number", "Unknown")

        chunk_index = metadata.get("chunk_index", "Unknown")

        context_part = f"""
        Document {index}
        Page Number: {page_number}
        Chunk Index: {chunk_index}

        Content:
        {text}
        """

        context_parts.append(context_part.strip())

    return "\n\n".join(context_parts)
