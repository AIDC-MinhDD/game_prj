class Generator:

    def generate(self, question: str, contexts: list[dict]) -> str:
        context_text = "\n".join(
            f"[score={c['score']:.3f}] {c['content']}"
            for c in contexts
        )
        return context_text