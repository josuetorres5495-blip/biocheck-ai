import time
from typing import List
from pypdf import PdfReader
from google import genai
import chromadb
from src.config import DATA_DIR, CHROMA_DIR, COLLECTION_NAME, GEMINI_API_KEY, EMBEDDING_MODEL

def extraer_chunks_pdf(chunk_size: int = 1500, overlap: int = 200) -> List[dict]:
    """Extrae texto por página del PDF ubicado en data/ y lo divide en fragmentos con metadatos."""
    pdfs = list(DATA_DIR.glob("*.pdf"))
    if not pdfs:
        raise FileNotFoundError(f"No se encontró ningún archivo PDF en {DATA_DIR}")
    reader = PdfReader(str(pdfs[0]))
    chunks = []
    for num_pag, page in enumerate(reader.pages, start=1):
        texto = (page.extract_text() or "").strip()
        if not texto:
            continue
        inicio = 0
        idx = 0
        while inicio < len(texto):
            trozo = texto[inicio:inicio + chunk_size]
            chunks.append({
                "id": f"pag_{num_pag}_chunk_{idx}",
                "texto": trozo,
                "pagina": num_pag
            })
            inicio += chunk_size - overlap
            idx += 1
    return chunks

def indexar_manual() -> int:
    """Genera embeddings con Gemini respetando el límite por minuto y los guarda en ChromaDB."""
    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY no configurada en .env")
    chunks = extraer_chunks_pdf()
    print(f"Total de fragmentos extraídos del manual: {len(chunks)}")
    client_genai = genai.Client(api_key=GEMINI_API_KEY)
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)
    chroma_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    try:
        chroma_client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass
    collection = chroma_client.create_collection(name=COLLECTION_NAME)

    batch_size = 50
    for i in range(0, len(chunks), batch_size):
        lote = chunks[i:i + batch_size]
        textos = [c["texto"] for c in lote]
        while True:
            try:
                res = client_genai.models.embed_content(model=EMBEDDING_MODEL, contents=textos)
                break
            except Exception as e:
                if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                    print("Límite por minuto alcanzado. Esperando 35 segundos para continuar...")
                    time.sleep(35)
                else:
                    raise e
        embeddings = [e.values for e in res.embeddings]
        collection.add(
            ids=[c["id"] for c in lote],
            documents=textos,
            embeddings=embeddings,
            metadatas=[{"pagina": c["pagina"]} for c in lote],
        )
        print(f"Indexados {min(i + batch_size, len(chunks))}/{len(chunks)} fragmentos...")
        time.sleep(32)
    return len(chunks)

if __name__ == "__main__":
    total = indexar_manual()
    print(f"Indexación completada exitosamente: {total} fragmentos guardados.")
