"""
Fake Telnyx (SMS + call control + media).

Responsibilities:
- Record "sent" SMS messages instead of sending them.
- Simulate incoming webhooks and call events for local testing.

TODO: Implement during Stage 2.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class FakeSmsEvent:
    mesage_id: str
    salon_id: str
    phone: str
    text: str

def make_sms_event(message_id: str, salon_id: str, phone: str, text: str) -> FakeSmsEvent:
    return FakeSmsEvent(
        message_id = message_id,
        salon_id = salon_id,
        phone = phone,
        text = text
    )
