from utils.pdf_processor import load_documents, chunk_text
from services.vector_db import add_to_database
from services.retriever import ask_question

def main():
    print("="*50)
    print("🤖 MOTOR DE RAG CORPORATIVO INICIADO")
    print("="*50)
    
    print("\nO que você deseja fazer?")
    print("1 - Ingerir novos PDFs da pasta 'data' para o Banco de Dados")
    print("2 - Conversar com a Base de Conhecimento (RAG)")
    
    escolha = input("\nDigite 1 ou 2: ")
    
    if escolha == '1':
        docs = load_documents("data")
        if not docs:
            print("⚠️ Nenhum PDF encontrado na pasta 'data'.")
            return
        
        for doc in docs:
            print(f"\nProcessando arquivo: {doc['filename']}")
            chunks = chunk_text(doc['content'])
            add_to_database(chunks, doc['filename'])
            
    elif escolha == '2':
        print("\n💬 Chat iniciado! (Digite 'sair' para encerrar)")
        while True:
            pergunta = input("\nVocê: ")
            if pergunta.lower() == 'sair':
                break
            
            resposta = ask_question(pergunta)
            print(f"\nIA: {resposta}")
            
    else:
        print("Opção inválida.")

if __name__ == "__main__":
    main()