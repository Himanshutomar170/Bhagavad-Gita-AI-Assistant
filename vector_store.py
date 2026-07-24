from langchain_community.vectorstores import FAISS

from config import VECTOR_DB_PATH


class VectorStore:

    def __init__(self):
        self.vector_db_path = VECTOR_DB_PATH

    def create_vector_store(self, documents, embeddings):
        vector_store = FAISS.from_documents(
            documents=documents,
            embedding=embeddings
        )

        vector_store.save_local(self.vector_db_path)

        return vector_store

    def load_vector_store(self, embeddings):
        return FAISS.load_local(
            self.vector_db_path,
            embeddings,
            allow_dangerous_deserialization=True
        )