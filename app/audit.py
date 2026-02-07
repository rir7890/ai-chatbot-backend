import json
from datetime import datetime
from sqlalchemy.exc import SQLAlchemyError
from app.db import SessionLocal
from app.models import AuditLog


#This File is Done For Understanding

AUDIT_LOG_FILE = 'audit_log.jsonl'

# def log_interaction(data: dict):
#     """
#         json.dumps(data) => this will dump the data od dict in string format
#         example - {key:value, key:value,} {key:value,key:value},..
#     """
#     data ['timestamp'] = datetime.utcnow().isoformat()
#     with open(AUDIT_LOG_FILE,'a') as f:
#         f.write(json.dumps(data) +'\n')
        
def log_interaction(data: dict):
    db = SessionLocal()
    try:
        audit = AuditLog(
            request_id=data['request_id'],
            user_id=data.get('user_id'),
            session_id=data.get("session_id"),
            
            system_prompt_version=data['system_prompt_version'],
            developer_prompt_version=data['developer_prompt_version'],
            model_provider=data["model_provider"],
            model=data["model"],
            model_parameters=json.dumps(data["model_parameters"]),

            user_message_masked=data["user_message_masked"],
            retrieved_documents=json.dumps(data["retrieved_documents"]),

            response=data["response"],
            decision_summary=data["decision_summary"],
            log_errors=json.dumps(data.get("log_errors")),
        )
        db.add(audit)
        db.commit()
    except SQLAlchemyError as e:
        db.rollback()
        raise RuntimeError(f"AUdit DB write failed: {e}")
    finally:
        db.close()

def read_audit_by_request_id(request_id: str):
    """
        To find the data from audit.db by using the filteration method
    """
    db = SessionLocal()
    try:
        return db.query(AuditLog).filter(AuditLog.request_id == request_id).first()
    finally:
        db.close()
        
def read_last_audit():
    """
        TEST-ONLY helper.
        Reads the last audit record from the log.

        f.readfiles() => it will return array of string , and in those string dict object is their
        example - [ '{key: value,...}\n', '{key:value,..}\n']
        
        json.loads() => this function is used to change the string into pyhton dict object
        for processing
    
    """
    with open(AUDIT_LOG_FILE, "r") as f:
        lines = f.readlines()
        if not lines:
            raise RuntimeError("No audit records found")
        return json.loads(lines[-1])