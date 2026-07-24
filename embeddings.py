from langchain_community.embeddings import HuggingFaceEmbeddings
from config import EMBEDDING_MODEL


class EmbeddingModel:

    def __init__(self):
        self.model_name = EMBEDDING_MODEL

    def load_embeddings(self):
        embeddings = HuggingFaceEmbeddings(
            model_name=self.model_name
        )

        return embeddings