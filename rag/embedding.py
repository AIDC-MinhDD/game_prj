import os
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

load_dotenv()

class EmbeddingModel:
    def __init__(self):
        self.model = SentenceTransformer(
            os.getenv("EMBEDDING_MODEL")
        )

    def encode(self, text: str):
        return self.model.encode(text).tolist()
