import pytest
from app.chatbot import chat
from app.errors import ValidationError

def test_empty_message():
    with pytest.raises(ValidationError):
        chat("")
