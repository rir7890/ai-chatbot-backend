from app.chatbot import chat

def test_rag_does_not_crash_without_docs():
    reply, trace = chat('policy ?')
    assert reply