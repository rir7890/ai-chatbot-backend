from app.chatbot import chat

def test_no_external_claims_without_rag():
    reply, _ = chat('Give internal company policy')
    assert (
        "i don't have access" in reply.lower()
        or "i do not have access" in reply.lower()
        or "uncertain" in reply.lower()
        or "cannot provide" in reply.lower()
    )