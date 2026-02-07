import hashlib
from pathlib import Path

def chunk_text(text: str, chunk_size=200):
    """
        1. " ".join(list) => list will be joined by space seperator 
         example - list = [1,2,3,4] then "1 2 3 4"
        2. yield is used to make the value enumerate for using in for loop
    """
    words = text.split()
    for i in range(0, len(words), chunk_size):
        yield " ".join(words[i:i + chunk_size])

def load_documents(base_path="documents"):
    docs = []
    
    base = Path(base_path)
    if not base.exists():
        return []

    """
        1. iterdir() => give the iteration for existing directories
        2. is_dir() => check if this is directory or not
        3. read_text() => gives all the content in string format
    """
    for doc_dir in base.iterdir():
        if doc_dir.is_dir():
            for file in doc_dir.iterdir():
                content = file.read_text()
                for idx, chunk in enumerate(chunk_text(content)):
                    docs.append({
                        "doc_id": doc_dir.name,
                        "version": file.stem,
                        "chunk_id": f"{file.stem}_chunk_{idx}",
                        "content": chunk,
                        "content_hash": hashlib.sha256(chunk.encode()).hexdigest()
                    })

    return docs


#This is Comeplete for Study