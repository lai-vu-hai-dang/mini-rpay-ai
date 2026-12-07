"""
Message history state.

Responsibilities:
- Store recent conversation messages per customer/tenant.

TODO: Implement during Stage 2.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Message:
    id: str
    salon_id: str
    phone: str
    text: str

_messages: dict[str, Message] = {}

def add_inbound(message: Message) -> bool:
    if message.id in _messages:
        return False

    _messages[message.id] = message
    return True

def get_message(message_id: str) -> Message | None:
    return _messages.get(message_id)

# Lesson 02 - Add function : Count total messages and Get message by Phone

def count_messages() -> int:
    return len(_messages)


# cách 1 - dùng vòng lặp
def get_message_by_phone_1(phone: str) -> list[Message]:
    result: list[Message] = []

    for message in _messages.values():
        if message.phone == phone:
            result.append(message)

    return result

# cách 2 - Same LINQ
def get_message_by_phone_2(phone: str) -> list[Message]:
    return [
        message 
        for message in _messages.values()
        if message.phone == phone
    ]

# bonus practice - get message by salon id
def get_message_by_salon_id_1(salon_id: str) -> list[Message]:
    result: list[Message] = []

    for message in _messages.values():
        if message.salon_id == salon_id:
            result.append(message)

    return result

def get_message_by_salon_id_2(salon_id: str) -> list[Message]:
    return [
        message 
        for message in _messages.values()
        if message.salon_id == salon_id
    ]
