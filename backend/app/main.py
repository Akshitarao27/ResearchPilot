from app.api.routes.documents import router as documents_router
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.api.routes.search import router as search_router
from app.core.config import get_settings
from app.core.llm import generate_response
from app.api.routes.research import router as research_router
settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="Agentic Research Intelligence Platform",
    version="1.0.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(documents_router)
app.include_router(search_router)
app.include_router(research_router)
class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    question: str
    answer: str


@app.get("/")
def home():
    return {
        "message": "Welcome to ResearchPilot API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        answer = generate_response(request.question)

        return ChatResponse(
            question=request.question,
            answer=answer,
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"AI response failed: {str(e)}",
        )
