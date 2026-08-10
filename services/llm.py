import google.generativeai as genai
from config.config import settings

class LLMError(Exception):
    """Custom exception for LLM-related errors."""
    pass

class LLMService:
    """Service class for generating answers using Google's Gemini API"""

    def __init__(self):

        #Initialize the API using the secure key from settings
        genai.configure(api_key=settings.gemini_api_key)

        #Load the chat model
        self.model = genai.GenerativeModel(settings.gemini_chat_model)

    def generate_answer(self, question: str, context: str) -> str:
        try:

            #Prompt Engineering: Forcing the AI to rely strictly on our context

            full_prompt = f"""You are a helpful, professional, and precise assistant.
            Answer the user's question based SOLELY and EXCLUSIVELY on the provided context below.
            If the answer is not present in the context, politely state that you do not have that information.
            
            Context: {context}

            Question:{question}
            """

            # Send the prompt to Gemini
            response = self.model.generate_content(full_prompt)

            return response.text

        except Exception as e:
            raise LLMError(f"Failed to generate answer with Gemini: {str(e)}")
