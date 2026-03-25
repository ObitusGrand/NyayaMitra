from fastapi import APIRouter

from app.api.routes import document, rag, voice, whatsapp

api_router = APIRouter()
api_router.include_router(voice.router, prefix="/voice", tags=["voice"])
api_router.include_router(rag.router, prefix="/rag", tags=["rag"])
api_router.include_router(document.router, prefix="/document", tags=["document"])
api_router.include_router(whatsapp.router, prefix="/whatsapp", tags=["whatsapp"])
