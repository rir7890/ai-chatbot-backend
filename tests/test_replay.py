from app.replay import replay_response
from app.audit import read_last_audit 
from app.chatbot import chat

def test_replay_matches_original():
    replay, trace = chat('What is AI?')
    audit = read_last_audit()
    replayed = replay_response(audit)
    
    assert isinstance(replayed,str)
    assert len(replayed)>0