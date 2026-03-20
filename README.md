# RAG Engine Corporativo

Uma pipeline de Retrieval-Augmented Generation (RAG) para conversar com bases de conhecimento locais não estruturadas (PDFs), para geração de insights e respostas altamente contextualizadas, utilizando o Modelo de Linguagem de Grande Escala (LLM) do Google Gemini e Bancos de Dados Vetoriais.

## Objetivo do Projeto
Transformar diretórios de documentos estáticos em uma base de conhecimento viva, conversacional e consultável. O sistema atua como um assistente corporativo inteligente, focando na recuperação de contexto exato a partir do seu próprio acervo, garantindo respostas embasadas exclusivamente no repertório indexado offline, sem alucinação.

## Arquitetura e Fluxo de Dados (RAG Pipeline)
O projeto foi desenhado sob o princípio de responsabilidade única (Single Responsibility Principle) e modularidade, dividindo a esteira em micro-etapas de Ingestão e Geração:

1. **Extract & Transform (Ingestão de Dados):** Leitura automatizada e otimizada de documentos formatação `.pdf` armazenados no diretório local e sanitização do texto, seguido de uma etapa de "chunking" (fatiamento do texto em blocos semânticos menores).
2. **Embedding & Storage (Vetorização):** Conversão dos *chunks* em densos vetores matemáticos (Embeddings) e persistência de dados localmente utilizando o banco de dados ChromaDB, permitindo indexação avançada e independente de serviços em nuvem para o armazenamento.
3. **Retrieval & Process (Busca Semântica):** Dado um *input* do usuário, o motor realiza cálculo de similaridade vetorial matemática para extrair os exatos fragmentos que respondam a dúvida em questão.
4. **Output / Generation:** Injeção do texto recuperado aos templates de prompt pré-configurados em tempo de execução, e envio do pacote à API do Google Gemini para reestruturação conversacional inteligente.

## AI Design & Engenharia de Contexto
A lógica de recuperação e a base de conhecimento foram completamente desacopladas do código-fonte conversacional.

- **Isolamento de Conhecimento:** Permite a expansão contínua do acervo colocando novos PDFs em pasta, sem que o *core* e as personas da IA precisem ser alteradas.
- **Injeção Dinâmica e Controle de Alucinação:** O sistema utiliza placeholders lógicos para acoplar os *chunks* resgatados instruindo a IA especificamente para usar *apenas* a injeção local como verdade absoluta.

## Estrutura do Projeto
```text
rag-engine/
├── chroma_data/             # Persistência do Banco de dados vetorial local (Ignorado no Git)
├── data/                    # Diretório raiz para ingestão dos PDFs de origem
├── scripts/                 # Scripts auxiliares e de diagnóstico
│   └── check_api_models.py  # Diagnóstico e listagem dos modelos disponíveis na sua API
├── services/
│   ├── retriever.py         # Orquestração da busca semântica, LLM e interação (Gemini)
│   └── vector_db.py         # Motor de injeção e comunicação com o ChromaDB
├── utils/
│   └── pdf_processor.py     # Regras de negócio de ETL e Text Chunking de documentos
├── main.py                  # Ponto de entrada (CLI Menu Orquestrador)
├── config.py                # Gerenciador de segurança e estado da aplicação
├── .env                     # Credenciais do ambiente (Ignorado no git)
├── .env.example             # Template seguro de chaves de ambiente
├── .gitignore
└── requirements.txt
```

## Stack Tecnológica
- **Linguagem:** Python 3.x
- **Processamento de Documentos:** pypdf
- **Speech-to-Text (STT) / LLM:** google-generativeai (Google Gemini API)
- **Vector Database (VDB):** chromadb
- **Segurança e Configuração:** python-dotenv

## Como Executar Localmente
1. Clone o repositório.

2. Crie e ative seu ambiente virtual (recomendado):
   ```bash
   python -m venv venv
   # No Windows: venv\Scripts\activate
   # No Linux/Mac: source venv/bin/activate
   ```

3. Instale as dependências executando o comando na raiz do projeto:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure suas credenciais criando um arquivo `.env` (ou copiando de `.env.example`) na raiz do projeto:
   ```env
   GEMINI_API_KEY=sua_chave_aqui
   ```

5. Faça upload (arraste) os PDFs que deseja analisar para a pasta `data/`.

6. Execute o orquestrador e siga as opções do menu interativo no terminal:
   ```bash
   python main.py
   ```
