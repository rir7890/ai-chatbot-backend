import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from app.rag_documents import load_documents

'''
    1. load_documents() => it return the data in this format
     [
        "doc_id": doc_dir.name,
        "version": file.stem,
        "chunk_id": f"{file.stem}_chunk_{idx}",
        "content": chunk,
        "content_hash": hashlib.sha256(chunk.encode()).hexdigest()
     ]
    2. SentenceTransformer("all-MiniLM-L6-v2") => this is the model which is used to convert the string 
        in vector point array. example => "1234" => [0.78,-0.77,0.87,..,upto 384 times] 
        This coordination is used to find the semantic meaning in other file so that it can find the similar 
        content for output
    3. embeddings = [
            [0.1, 0.2, 0.3],   # doc 1
            [0.5, -0.1, 0.2],  # doc 2
            [0.3, 0.8, 0.1]    # doc 3
        ]
    4. embedding.shape = (n,384) [ n is no. of documents]
    5. faiss.IndexFlatL2(384) => to set the faiss with dimension for document search
'''
class VectorStore:
    def __init__(self):
        self.docs = load_documents()
        self.index = None
        self.model = None
        
        if not self.docs:
            return
        
        #lazy load model
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        
        embeddings = self.model.encode(
                [d["content"] for d in self.docs],
                convert_to_numpy=True,
                normalize_embeddings=True
            ).astype('float32')
        
        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(np.array(embeddings))

    def search(self, query: str, top_k=3):
        """
            1. This function is used for document search
            2. query_vec => array([[ 0.12, -0.03, 0.45, ..., 0.08]], dtype=float32)
            3. astype('float32') => Converts the array to 32-bit floats (FAISS requires this).
            3. top_k = how many closest documents you want to retrieve
            4. k => value must be smaller than the documents that are present
            5.  Distances: [[0.05, 1.20, 2.34]]   # smaller = more similar
                Indices: [[0, 1, 2]] # index 0 = "I love cats" is closest
        """
        # Guard conditions
        if not self.index or not query or not query.strip():
            return []
        
        try:
            query_vec = self.model.encode(
                    [query],
                    convert_to_numpy=True,
                    normalize_embeddings=True
                ).astype('float32')
            
            k = min(top_k,len(self.docs))
            distances, indices = self.index.search(query_vec, k)
            
            return [self.docs[i] for i in indices[0]]
        except Exception:
            return []


#This is complete with study