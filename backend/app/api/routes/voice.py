from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class STTRequest(BaseModel):
    language: str = "en"
    audio_url: str | None = None


class TTSRequest(BaseModel):
    text: str
    language: str = "en"


@router.post("/stt")
def speech_to_text(_: STTRequest) -> dict[str, object]:
    return {
        "status": "not_implemented",
        "message": "STT pipeline scaffolded for Phase 1.",
        "transcript": None,
    }


@router.post("/tts")
def text_to_speech(_: TTSRequest) -> dict[str, object]:
    return {
        "status": "not_implemented",
        "message": "TTS pipeline scaffolded for Phase 1.",
        "audio_url": None,
    }
