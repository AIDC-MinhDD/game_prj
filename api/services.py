import logging
import time
from rag.pipeline import RagPipeline
from agent.chat_agent import ChatAgent

logger = logging.getLogger("API")

class RagService:
    def __init__(self):
        self.pipeline = RagPipeline()

    def query(self, question: str, top_k: int):
        start = time.time()
        result = self.pipeline.run(question, top_k)


        elapsed = round(time.time() - start, 3)

        logger.info(
            f"API /rag/query | top_k={top_k} | time={elapsed}s"
        )

        return result

class ChatService:
    def __init__(self):
        self.agent = ChatAgent()

    def chat(self, question: str, top_k: int):
        return self.agent.chat(question, top_k)    
