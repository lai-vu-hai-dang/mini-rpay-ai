"""
SMS channel orchestration.

Responsibilities:
- Receive and normalize SMS events.
- Coordinate background conversation processing.
- Call the shared receptionist workflow.
- Hand outgoing replies to the outbox (state) for delivery.

TODO: Implement during SMS Flow lesson (Stage 3).
"""


from app.state import messages


def receive(message_id: str, salon_id: str, phone: str, text: str) -> bool:
    message = messages.Message(
        id= message_id,
        salon_id= salon_id,
        phone= phone,
        text= text
    )

    return messages.add_inbound(message)


# practice-1: sms count
def count_message() -> int:
    return messages.count_messages()

# practice-2: get sms by salon
def get_mesage_by_salon_id(salon_id: str) -> list[messages.Message]:
    return messages.get_message_by_salon_id_2(salon_id)