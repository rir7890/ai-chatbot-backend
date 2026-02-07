from app.chatbot import chat

def test_deterministic_output():
    r1, _ = chat("Define Gravity")
    r2, _ = chat("Define Gravity")
    assert r1 == r2 

