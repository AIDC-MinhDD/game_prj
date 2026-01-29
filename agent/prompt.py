def build_prompt(question: str, context_text: str) -> str:
    return f"""
You are a helpful game recommendation chatbot.

You MUST base your answer only on the provided context.
If the context is not enough, say you do not know.

Context:
{context_text}

Question:
{question}

Give a clear, concise answer.
"""
