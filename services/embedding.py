import google.generativeai as genai
from config.config import settings

class EmbeddingError(Exception):
    """Custom exception for embedding-related errors."""

class EmbeddingService:
    """Service class for generating embeddings using OpenAI's API."""
    
    def __init__(self):
        genai.configure(api_key=settings.gemini_api_key)

        self.model = f"models/{settings.gemini_embedding_model}"

    def embeddings_generate(self, texts: list[str]) -> list[list[float]]:
        try:
            response = genai.embed_content(
                model=self.model,
                content = texts,
                task_type = "retrieval_document"
            )
            return response['embedding']

        except Exception as e:
            raise EmbeddingError(f"Error in generation embeddign in Gemini: {str(e)}")