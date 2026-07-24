from vector_store import VectorStore
from embeddings import EmbeddingModel
from config import TOP_K


class BhagavadGitaRetriever:

    def __init__(self):

        embedding_model = EmbeddingModel()
        embeddings = embedding_model.load_embeddings()

        vector_store = VectorStore()
        self.vector_db = vector_store.load_vector_store(embeddings)

    def retrieve(self, query):

        results = self.vector_db.similarity_search(
            query=query,
            k=TOP_K
        )

        return results