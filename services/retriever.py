import google.generativeai as genai
from config import GEMINI_API_KEY
from services.vector_db import generate_embeddings, collection

genai.configure(api_key=GEMINI_API_KEY)

def ask_question(question):
    """Processes user query, vectorizes it, and retrieves context from the vector database for LLM generation."""
    print("\n🔍 Buscando nos documentos...")
    
    question_vector = generate_embeddings(question)
    
    if not question_vector:
        return "Erro ao processar a pergunta."

    results = collection.query(
        query_embeddings=[question_vector],
        n_results=3
    )
    
    if not results['documents'][0]:
        return "Não encontrei informações relevantes no banco de dados."

    context = "\n\n---\n\n".join(results['documents'][0])
    
    prompt = f"""Você é um assistente corporativo especialista em análise de dados operacionais.
Sua tarefa é responder à pergunta do usuário baseando-se ESTRITAMENTE no contexto fornecido abaixo.
Se a resposta não estiver clara no contexto, diga "A informação não consta nos documentos fornecidos." Não invente dados.

CONTEXTO EXTRAÍDO DOS DOCUMENTOS:
{context}

PERGUNTA DO USUÁRIO:
{question}
"""

    print("🧠 Raciocinando sobre os dados encontrados...")
    
    model = genai.GenerativeModel('models/gemini-2.5-flash')
    response = model.generate_content(prompt)
    
    return response.text