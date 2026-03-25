from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

from app.core.config import settings

router = APIRouter()


class WhatsAppInboundMessage(BaseModel):
    object: str | None = None
    entry: list[dict[str, object]] = []


@router.get("/webhook")
def verify_webhook(
    hub_mode: str = Query(alias="hub.mode"),
    hub_verify_token: str = Query(alias="hub.verify_token"),
    hub_challenge: str = Query(alias="hub.challenge"),
) -> str:
    if hub_mode != "subscribe" or hub_verify_token != settings.whatsapp_webhook_verify_token:
        raise HTTPException(status_code=403, detail="Webhook verification failed")
    return hub_challenge


@router.post("/webhook")
def receive_message(_: WhatsAppInboundMessage) -> dict[str, str]:
    return {
        "status": "accepted",
        "message": "Inbound WhatsApp webhook scaffolded for Phase 1.",
    }
