
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer


# 1. Load the embedding model
embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


# 2. Persistent ChromaDB storage
DB_PATH = Path(__file__).resolve().parents[2] / "data" / "chroma_db"
DB_PATH.mkdir(parents=True, exist_ok=True)

client = chromadb.PersistentClient(path=str(DB_PATH))

collection = client.get_or_create_collection(
    name="researchpilot_documents",
    metadata={"hnsw:space": "cosine"}
)


# 3. Generate embeddings
def generate_embeddings(texts: list[str]) -> list[list[float]]:
    embeddings = embedding_model.encode(
        texts,
        normalize_embeddings=True
    )

    return embeddings.tolist()


# 4. Store document chunks
def store_chunks(chunks: list[dict], document_id: str):

    if not chunks:
        raise ValueError("No chunks provided.")

    ids = [
        f"{document_id}_{index}"
        for index in range(len(chunks))
    ]

    documents = [chunk["text"] for chunk in chunks]

    metadatas = [
        {
            "document_id": document_id,
            "page_number": chunk["page_number"],
            "chunk_index": chunk["chunk_index"]
        }
        for chunk in chunks
    ]

    embeddings = generate_embeddings(documents)

    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=embeddings
    )

    return {
        "document_id": document_id,
        "stored_chunks": len(chunks)
    }


# 5. Search relevant chunks
def search_chunks(
    query: str,
    document_id: str | None = None,
    n_results: int = 5
):

    if not query.strip():
        raise ValueError("Search query cannot be empty.")

    if collection.count() == 0:
        return {"ids": [[]], "documents": [[]], "metadatas": [[]], "distances": [[]]}

    filters = {"document_id": document_id} if document_id else None

    query_embedding = generate_embeddings([query])

    result_count = min(n_results, collection.count())

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=result_count,
        where=filters
    )

    return results
# 6. Delete document chunks
def delete_document_chunks(document_id: str):

    existing = collection.get(
        where={"document_id": document_id}
    )

    chunk_ids = existing.get("ids", [])

    if chunk_ids:
        collection.delete(ids=chunk_ids)

    return {
        "document_id": document_id,
        "deleted_chunks": len(chunk_ids)
    }
