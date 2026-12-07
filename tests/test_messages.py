from app.state.messages import Message, add_inbound, get_message


def test_add_message():
    message = Message(
        id="sms_001",
        salon_id="salon_001",
        phone="+1234567890",
        text="Hello, this is a test message."
    )

    result = add_inbound(message)

    assert result is True
    assert get_message("sms_001") == message