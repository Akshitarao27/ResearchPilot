
def build_citations(documents: list[dict]) -> list[dict]:

    citations = []

    for index, document in enumerate(documents, start=1):

        metadata = document.get("metadata", {})

        citation = {
            "source_id": index,
            "page_number": metadata.get("page_number"),
            "chunk_index": metadata.get("chunk_index"),
            "text": document["text"]
        }

        citations.append(citation)

    return citations
