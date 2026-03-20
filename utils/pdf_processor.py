import os
from pypdf import PdfReader

def load_documents(data_dir="data"):
    """Reads PDF files from directory and extracts raw text."""
    documents = []
    
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        return documents

    for filename in os.listdir(data_dir):
        if filename.endswith(".pdf"):
            filepath = os.path.join(data_dir, filename)
            try:
                reader = PdfReader(filepath)
                text = ""
                for page in reader.pages:
                    extracted = page.extract_text()
                    if extracted:
                        text += extracted + "\n"
                
                documents.append({"filename": filename, "content": text})
                print(f"✅ Extraído: {filename}")
            except Exception as e:
                print(f"❌ Erro ao ler {filename}: {e}")
                
    return documents

def chunk_text(text, chunk_size=1000, overlap=200):
    """
    Splits text into chunks with defined overlap to retain semantic context.
    """
    chunks = []
    start = 0
    text_length = len(text)
    
    while start < text_length:
        end = start + chunk_size
        chunks.append(text[start:end])
        start += (chunk_size - overlap) 
        
    return chunks