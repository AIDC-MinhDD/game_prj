import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

class LLM:
    def __init__(self):
        api_key = os.getenv("GOOGLE_API_KEY")
        model_name = os.getenv("MODEL_NAME", "gemini-2.5-flash")

        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in .env")

        self.client = genai.Client(api_key=api_key)
        self.model = model_name


    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
        model=self.model,
        contents=prompt
    )
        return response.text.strip()
