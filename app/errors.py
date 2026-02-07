from fastapi import Request
from fastapi.responses import JSONResponse
import traceback
from uuid import uuid4

class AIError(Exception):
    code = "AI_ERROR"
    status = 500
    message = "AI system error"
    
    def __init__(self, detail: str = None):
        self.detail = detail or self.message
        super().__init__(self.detail)
        
class ValidationError(AIError):
    code = "VALIDATION_ERROR"
    status = 400
    message = "Validation failed"
    
class ModelError(AIError):
    code = "MODEL_ERROR"
    status = 502
    message = "Model execution failed"
    
class RAGError(AIError):
    code = "RAG_ERROR"
    status = 500
    message = "Document retrival failed"
    
class AuditError(AIError):
    code = "AUDIT_ERROR"
    status = 500
    message = "Audit logging failed"


def register_exception_handlers(app):
    #This below line catches all the error using fastapi
    @app.exception_handler(AIError)  
    
    async def global_exception_handler(_: Request, exc: AIError):
        #below code will show the error in the console
        # traceback.print_exc() 
        return JSONResponse(
            status_code=exc.status,
            content={
                "error_id": str(uuid4()),
                "error_code": exc.code,
                "message": exc.message,
                "detail": exc.detail
            }
        )

#This is also Done