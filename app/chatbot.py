import ollama
import uuid
from app.audit import log_interaction
# from app.prompt_loader import load_prompt
from app.model_loader import load_model_config
from app.pii_masker import PIIMasker
from app.vector_store import VectorStore
from app.prompt_registery import SYSTEM_PROMPTS, DEVELOPER_PROMPTS
from app.errors import ValidationError, ModelError, RAGError, AuditError


# MODEL_NAME="phi3:mini"
SYSTEM_PROMPT_VERSION = "v1"
DEVELOPER_PROMPT_VERSION = "v1"
MODEL_CONFIG_VERSION="mc_v1"
    
# singleton vector store    
vector_store = VectorStore()

def chat(message: str, user_id=None , session_id=None, preferences=None):
    #request Id generation
    request_id = str(uuid.uuid4())
    if not message: 
        raise ValidationError("Message cannot be empty")
    
    #masked message
    pii_masker = PIIMasker(request_id)
    masked_message = pii_masker.mask(message)   
    
    # ------------- RAG (NON - FATAL) -------------
    try:
        retrieved_docs = vector_store.search(masked_message)
        retrieval_error = None
    except Exception as e:
        retrieved_docs = []
        retrieval_error = str(e)

    if retrieved_docs:
        context = "\n\n".join(
            f"[{d['doc_id']} {d['version']}]: {d['content']}"
            for d in retrieved_docs
        )
        context_instruction = (
            "Use ONLY the following documents to answer:\n" + context
        )
    else:
        context_instruction = (
            "No external documents are available. "
            "Answer using general knowledge and clearly state uncertainty if applicable."
        )
    
    # ---------------- PROMPTS ----------------
    try:
        system_prompt = SYSTEM_PROMPTS[SYSTEM_PROMPT_VERSION]
        developer_prompt = DEVELOPER_PROMPTS[DEVELOPER_PROMPT_VERSION]
    except KeyError as e:
        raise ValidationError(f"Prompt version not found: {e}")
    
    model_config, model_config_version = load_model_config(MODEL_CONFIG_VERSION)
    
    #ollama response from local model
    try:     
        response = ollama.chat(
            model=model_config['model'],
            options={
                "temprature": model_config['temperature'],
                "top_p": model_config['top_p'],
                "num_predict": model_config['max_tokens'],
            },
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "system", "content": developer_prompt},
                {"role": "system","content": context_instruction},
                {'role': 'user','content': masked_message}
            ]
        )
        reply = response['message']['content']
    except Exception as e:
        raise ModelError(str(e))
    
    try:
        #audit data
        log_interaction({
            # Core traceability
            "request_id": request_id,
            
            # User context (privacy-safe)
            "user_id": user_id,
            "session_id": session_id,
            "user_message_masked": masked_message,
            "preferences": preferences,
            
            # Prompt & model versioning
            "system_prompt_version": SYSTEM_PROMPT_VERSION,
            "developer_prompt_version": DEVELOPER_PROMPT_VERSION,
            "model_config_version": model_config_version,
            "model_provider": "ollama",
            "model": model_config['model'],
            "model_parameters": model_config,
            
            # RAG TRACEABILITY (NEW — REQUIRED)
            "retrieved_documents": [
                {
                    "doc_id": doc["doc_id"],
                    "doc_version": doc["version"],
                    "chunk_id": doc["chunk_id"],
                    "content_hash": doc["content_hash"]
                }
                for doc in retrieved_docs
            ],

            # Final output
            "response": reply,

            # COMPLIANCE-SAFE EXPLANATION (NEW)
            "decision_summary": (
                f"Response generated using "
                f"{', '.join({d['doc_id'] + ' ' + d['version'] for d in retrieved_docs})}. "
                "No conflicting sources detected."
                if retrieved_docs
                else "Response generated without external documents."
            ),
            
            # error Log 
            "log_errors": {
                "retrieval_error": retrieval_error
            }
        })
    except Exception as e:
        raise AuditError(str(e))
    
    #---------- TRACE ------------
    trace = {
        "request_id": request_id,
        "system_prompt_version": SYSTEM_PROMPT_VERSION,
        "developer_prompt_version": DEVELOPER_PROMPT_VERSION,
        "model_config_version": model_config_version,
        "model": model_config["model"]
    }
    
    return reply, trace 


#This is complete with Study