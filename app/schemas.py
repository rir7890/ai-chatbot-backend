from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

class ChatInput(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    user_id: Optional[str] = Field(None, max_length=100)
    session_id: Optional[str] = Field(None, max_length=100)
    preferences: Dict[str, Any] = Field(default_factory=dict)
