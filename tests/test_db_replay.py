from app.chatbot import chat
from app.audit import read_audit_by_request_id
from app.replay import replay_response, audit_row_to_record

'''
    command to run sepcific file for pytest:
      - pytest tests/test_db_replay.py -v
'''

def test_db_replay_consistency():
    reply, trace = chat('Explain machine learning?')
    audit = read_audit_by_request_id(trace['request_id'])
    
    assert audit is not None or reply is not None
    
    record = audit_row_to_record(audit)
    replayed = replay_response(record['request_id'])
    
    assert isinstance(replayed, str)
    assert len(replayed) > 10
    
    
    