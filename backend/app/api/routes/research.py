
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.graph.workflow import research_graph


router = APIRouter(
    prefix="/api/research",
    tags=["Research"]
)


class ResearchRequest(BaseModel):
    query: str = Field(min_length=1)
    document_id: str | None = None
    chat_history: list[dict] = []


@router.post("/ask")
def ask_research_question(request: ResearchRequest):
    try:
        initial_state = {
            "query": request.query,
            "chat_history": request.chat_history,
            "document_id": request.document_id,
            "subqueries": [],
            "documents": [],
            "relevant_documents": [],
            "context": "",
            "retry_performed": False,
            "answer": "",
            "citations": [],
            "total_sources": 0
        }

        result = research_graph.invoke(initial_state)

        return {
            "query": request.query,
            "answer": result["answer"],
            "citations": result["citations"],
            "total_sources": result["total_sources"],
            "retry_performed": result["retry_performed"]
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Research request failed: {str(error)}"
        ) from error
