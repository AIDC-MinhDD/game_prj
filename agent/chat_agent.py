from rag.pipeline import RagPipeline
from agent.llm import LLM
from agent.prompt import build_prompt

class ChatAgent:
    def __init__(self):
        self.rag = RagPipeline()
        self.llm = LLM()

    def chat(self, question: str, top_k: int):
        # 1. RAG
        rag_result = self.rag.run(question, top_k)

        contexts = rag_result["contexts"]
        context_text = rag_result["answer"]

        # 2. Prompt
        prompt = build_prompt(question, context_text)

        # 3. Gemini
        answer = self.llm.generate(prompt)

        return {
            "answer": answer,
            "contexts": contexts
        }
