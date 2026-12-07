"""
Telnyx-facing routes.

Responsibilities:
- SMS webhook endpoint -> delegate to channels.sms.
- Call-control webhook endpoint -> delegate to channels.voice.
- Media-stream WebSocket endpoint -> delegate to channels.voice.

TODO: Implement the SMS webhook during Stage 3, voice routes during Stage 6.
"""

from fastapi import APIRouter
from pydantic import BaseModel

from app.channels.sms import service


router = APIRouter(
    prefix="/telnyx",
    tags=["Telnyx"],
)

class SmsWebhookRequest(BaseModel):
    mesage_id: str
    salon_id: str
    phone: str
    text: str

@router.post("/sms")
def receive_sms(request: SmsWebhookRequest):
    saved = service.receive(
        message_id = request.mesage_id,
        salon_id = request.salon_id,
        phone = request.phone,
        text = request.text
    )
    return {
        "received": True,
        "is_new": saved
    }

# practice-1: sms count
@router.get("/sms/count")
def count_message() -> dict[str, int]:
    count = service.count_message()
    return {
        "total": count
    }

# practice-2: get sms by salon
@router.get("/sms/salon/{salon_id}")
def get_message_by_salon_id(salon_id: str):
    count = service.count_message()
    messages = service.get_mesage_by_salon_id(salon_id)
    return {
        "salon_id": salon_id,
        "total": count,
        "messages": messages
    }
