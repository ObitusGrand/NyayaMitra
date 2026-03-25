from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class DocumentGenerateRequest(BaseModel):
    template_name: str
    input_payload: dict[str, object]


class DocumentHashRequest(BaseModel):
    document_id: str
    document_sha256: str


@router.post("/generate")
def generate_document(_: DocumentGenerateRequest) -> dict[str, object]:
    return {
        "status": "not_implemented",
        "message": "Document generation scaffolded for Phase 1.",
        "document_url": None,
    }


@router.post("/hash")
def hash_document_onchain(_: DocumentHashRequest) -> dict[str, object]:
    return {
        "status": "not_implemented",
        "message": "Polygon hashing workflow scaffolded for Phase 1.",
        "tx_hash": None,
    }
