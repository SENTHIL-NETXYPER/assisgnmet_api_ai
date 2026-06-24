import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings:
    @property
    def groq_api_key(self) -> str:
        return os.getenv("GROQ_API_KEY", "")

    @property
    def groq_model(self) -> str:
        return os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

settings = Settings()
