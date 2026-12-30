# Configuración de modelos
EMBEDDING_MODEL = "gemini-embedding-2-preview"
QUERY_MODEL = "gemini-3.5-flash-lite"
GENERATION_MODEL = "gemini-3.6-flash"

# Configuración del vector store
CHROMA_DB_PATH = "C:\\Users\\Fran\\Desktop\\Curso de Agentes\\Udemy\\curso_langchain\\asistente-legal-RAG\\chroma_db"

# Configuración del retriever
SEARCH_TYPE = "mmr"
MMR_DIVERSITY_LAMBDA = 0.7
MMR_FETCH_K = 20
SEARCH_K = 2