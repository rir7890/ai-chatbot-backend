import ollama
import json
from app.prompt_registery import SYSTEM_PROMPTS, DEVELOPER_PROMPTS
from app.audit import read_audit_by_request_id

def replay_response(request_id: str):
    ##New audit data request function added
    audit =  read_audit_by_request_id(request_id)
    if not audit:
        raise ValueError('Audit record not found')
    
    try:
        system_prompt = SYSTEM_PROMPTS[audit.system_prompt_version]
        developer_prompt = DEVELOPER_PROMPTS[audit.developer_prompt_version]
    except KeyError:
        return "Replay failed: prompt version not found."

    messages = [
        {"role": "system","content": system_prompt},
        {"role": "system","content": developer_prompt}
    ]

    # # Reconstruct RAG context using original content hashes (best possible replay)
    # retrieved_docs = audit_record.get("retrieved_documents", [])    
    
    #document retrieved
    retrieved_docs = json.loads(audit.retrieved_documents or "[]")
    if retrieved_docs:
        context = "\n\n".join(
            d["chunk_id"] for d in retrieved_docs
        )
        messages.append({
            "role": "system",
            "content": f"Use ONLY these document chunks:\n{context}"
        })

    messages.append({
        "role": "user",
        "content": audit.user_message_masked
    })

    try:
        response = ollama.chat(
            model=audit.model,
            messages=messages,
            options=json.loads(audit.model_parameters)
        )
        return response["message"]["content"]
    except Exception as e:
        return f"Replay failed due to model error: {str(e)}"

def audit_row_to_record(audit):
    return {
        "request_id": audit.request_id,
        "user_message_masked": audit.user_message_masked,
        "system_prompt_version": audit.system_prompt_version,
        "developer_prompt_version": audit.developer_prompt_version,
        "model": audit.model,
        "model_parameters": json.loads(audit.model_parameters),
        "retrieved_documents": json.loads(audit.retrieved_documents or "[]"),
    } 

#This is completed with study
