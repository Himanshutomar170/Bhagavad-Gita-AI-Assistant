from loader import BhagavadGitaLoader
from embeddings import EmbeddingModel
from vector_store import VectorStore


def build_index():

    # Load dataset
    loader = BhagavadGitaLoader()
    df = loader.load_data()

    # Convert to LangChain Documents
    documents = loader.create_documents(df)

    # Load embedding model
    embedding_model = EmbeddingModel()
    embeddings = embedding_model.load_embeddings()

    # Create and save FAISS
    vector_store = VectorStore()
    vector_store.create_vector_store(documents, embeddings)

    print("✅ FAISS Vector Store Created Successfully!")


if __name__ == "__main__":
    build_index()