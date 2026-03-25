from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class RAGQueryRequest(BaseModel):
    question: str
    language: str = "en"


@router.post("/query")
def rag_query(_: RAGQueryRequest) -> dict[str, object]:
    return {
        "status": "not_implemented",
        "message": "RAG retrieval and reasoning scaffolded for Phase 1.",
        "sources": [],
        "answer": None,
    }
