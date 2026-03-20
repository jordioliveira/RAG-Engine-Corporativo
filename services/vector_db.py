import chromadb
import google.generativeai as genai
import time
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

chroma_client = chromadb.PersistentClient(path="./chroma_data")
collection = chroma_client.get_or_create_collection(name="base_conhecimento")

def generate_embeddings(text, max_retries=5):
    """Generates embeddings and handles API rate limits via simple backoff."""
    for tentativa in range(max_retries):
        try:
            result = genai.embed_content(
                model="models/gemini-embedding-001",
                content=text
            )
            return result['embedding']
        except Exception as e:
            print(f"   ⚠️ API ocupada (Tentativa {tentativa + 1}/{max_retries}). Aguardando 10s para re-tentar esse pedaço...")
            time.sleep(10)
            
    print("❌ Falha crítica: O Google recusou esse pedaço após 5 tentativas.")
    return None

def add_to_database(chunks, filename):
    print(f"Buscando embeddings no Gemini e salvando {len(chunks)} chunks no ChromaDB...")
    print("⏳ Iniciando processamento cadenciado e blindado...")
    
    for i, chunk in enumerate(chunks):
        chunk_id = f"{filename}_chunk_{i}"
        
        vector = generate_embeddings(chunk)
        
        if vector:
            collection.add(
                documents=[chunk],
                embeddings=[vector],
                metadatas=[{"source": filename}],
                ids=[chunk_id]
            )
            print(f"✅ Chunk {i+1}/{len(chunks)} salvo no banco.")
            
        time.sleep(4)
        
    print("🎉 Documentos vetorizados e salvos com sucesso no banco de dados!")