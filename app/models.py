from sqlalchemy import Column, String, Text, DateTime
from sqlalchemy.sql import func
from app.db import Base

class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    request_id = Column(String,primary_key=True,index=True)
    user_id = Column(String,nullable=True)
    session_id = Column(String, nullable=True)
    system_prompt_version = Column(String)
    developer_prompt_version = Column(String)
    model_provider = Column(String)
    model=Column(String)
    model_parameters = Column(Text)
    
    user_message_masked = Column(Text)
    retrieved_documents = Column(Text) 

    response = Column(Text)
    decision_summary = Column(Text)
    log_errors = Column(Text)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())