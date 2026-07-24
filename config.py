# Path to the Bhagavad Gita dataset
DATASET_PATH = "data/bhagavad_gita.csv"

# Embedding model used for generating vector embeddings
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Location where the FAISS vector database will be stored
VECTOR_DB_PATH = "storage/faiss_index"

# Number of relevant documents to retrieve
TOP_K = 5

# Languages supported by the chatbot
SUPPORTED_LANGUAGES = ["en", "hi"]

# Gemini Model
GEMINI_MODEL = "gemini-3.6-flash"

# Debug Mode
DEBUG = False