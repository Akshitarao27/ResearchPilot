
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.retrieval.vector_store import search_chunks


router = APIRouter(
    prefix="/api/search",
    tags=["Search"]
)


class SearchRequest(BaseModel):
    query: str = Field(min_length=1)
    document_id: str | None = None
    top_k: int = Field(default=5, ge=1, le=20)


@router.post("/")
def search_documents(request: SearchRequest):

    try:
        results = search_chunks(
            query=request.query,
            document_id=request.document_id,
            n_results=request.top_k
        )

        retrieved_chunks = []

        for document, metadata, distance in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0]
        ):
            retrieved_chunks.append({
                "text": document,
                "page_number": metadata["page_number"],
                "chunk_index": metadata["chunk_index"],
                "distance": distance
            })

        return {
            "query": request.query,
            "total_results": len(retrieved_chunks),
            "results": retrieved_chunks
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Search failed: {str(error)}"
        ) from error
