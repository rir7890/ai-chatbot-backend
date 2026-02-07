from fastapi import FastAPI, HTTPException
from app.schemas import ChatInput
from app.chatbot import chat
import json
import os
from app.replay import replay_response
from app.errors import register_exception_handlers

app = FastAPI(title="Auditable AI ChatBot")
register_exception_handlers(app)

@app.post('/chat')
def chat_api(input: ChatInput):
    
    reply, trace = chat(
        message=input.message,
        user_id=input.user_id,
        session_id=input.session_id,
        preferences=input.preferences
    )
    
    return {
        'request_id': trace['request_id'],
        'ai_reply': reply,
        'trace': trace
    }

@app.get("/replay/{request_id}")
###New Code
def replay(request_id: str):
    regenerated = replay_response(request_id)
    return {
        'request_id': request_id,
        'replayed_response': regenerated
    }

###Old Code
# def replay(request_id: str):
#     if not request_id or len(request_id)>100:
#         raise HTTPException(status_code=400,detail="Invalid request ID")
    
#     if not os.path.exists("audit_log.jsonl"):
#         raise HTTPException(status_code=404, detail="audit log not found")
#     try:
#         with open("audit_log.jsonl") as f:
#             for line in f:
#                 record = json.loads(line)
#                 if record.get("request_id") == request_id:
#                     regenerated = replay_response(record)
#                     return {
#                         "request_id": request_id,
#                         "original_response": record["response"],
#                         "replayed_response": regenerated
#                     }
#     except json.JSONDecodeError:
#         raise HTTPException(
#             status_code=500,
#             detail="Audit log is corrupted"
#         )

#     raise HTTPException(status_code=404, detail="Request ID not found")

#This is complete for study