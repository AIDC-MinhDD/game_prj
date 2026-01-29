import logging
import time
from rag.embedding import EmbeddingModel
from rag.retriever import Retriever
from rag.generator import Generator

logger = logging.getLogger("RAG")

class RagPipeline:
    def __init__(self):
        self.embedder = EmbeddingModel()
        self.retriever = Retriever()
        self.generator = Generator()

    def run(self, question: str, top_k: int):
        start = time.time()

        vector = self.embedder.encode(question)
        contexts = self.retriever.search(vector, top_k)
        context_text = self.generator.generate(question, contexts)

        elapsed = round(time.time() - start, 3) 

        logger.info(
            f"RAG completed | top_k={top_k} | contexts={len(context_text)} | time={elapsed}s"
        )

        return {
            "answer": context_text,
            "contexts": contexts
        }
