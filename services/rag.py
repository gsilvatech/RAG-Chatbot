from config.config import settings
from services.embedding import EmbeddingService
from services.llm import LLMService
from services.vector import VectorService
from services.pdf import read_pdf
from services.chunk import ChunkService

class RagService:
    """Orchestrator class that ties all system services together."""

    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.llm_service = LLMService()
        self.vector_service = VectorService()
        self.chunk_service = ChunkService()

    def process_new_document(self, pdf_path: str):
        """Pipeline 1: Exctracts text from PDF, creates embeddings, and saves them."""

        # 1. Read PDF
        text = read_pdf(pdf_path)

        # 2. Split into chunks
        chunks = self.chunk_service.chunk_text(
            text=text,
            chunk_size=settings.rag_chunk_size,
            chunk_overlap=settings.rag_chunk_overlap
        )

        # 3. Generate Embeddings
        vectors = self.embedding_service.embeddings_generate(chunks)

        # 4. Save to Vector DB
        self.vector_service.save_to_database(chunks, vectors)

        return {"message": "Document processed and saved successfully."}

    def answer_question(self, user_question: str) -> str:
        """Pipeline 2: Embeds the user question, retrieves context, and generates an answer."""

        # embeddings_generate returns a list of lists.
        # We extract the first index [0] to get the single vector for our question.

        vectors_list = self.embedding_service.embeddings_generate([user_question])
        question_vector = vectors_list[0]

        # Search for the most relevant text chunks in ChromaDB
        context = self.vector_service.search_similar(question_vector)

        # Generate the final answer passing the retrieved context and the question
        final_answer = self.llm_service.generate_answer(user_question, context)

        return final_answer
        