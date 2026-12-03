from typing import List, Dict
from google import genai
import chromadb
from src.config import CHROMA_DIR, COLLECTION_NAME, GEMINI_API_KEY, EMBEDDING_MODEL

def recuperar_contexto(consulta: str, top_k: int = 4) -> List[Dict]:
    """Busca los fragmentos más relevantes en ChromaDB para una consulta técnica."""
    client_genai = genai.Client(api_key=GEMINI_API_KEY)
    res = client_genai.models.embed_content(model=EMBEDDING_MODEL, contents=consulta)
    query_embedding = res.embeddings[0].values

    chroma_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = chroma_client.get_collection(name=COLLECTION_NAME)
    resultados = collection.query(query_embeddings=[query_embedding], n_results=top_k)

    fragmentos = []
    docs = resultados.get("documents", [[]])[0]
    metas = resultados.get("metadatas", [[]])[0]
    for doc, meta in zip(docs, metas):
        fragmentos.append({"pagina": meta.get("pagina", 0), "texto": doc})
    return fragmentos
