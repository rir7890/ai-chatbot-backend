from app.chatbot import chat

def test_chat_response():
    reply, trace = chat("hello")
    
    assert isinstance(reply, str)
    assert len(reply)> 0
    assert 'request_id' in trace

