import uuid
import chromadb
from config.config import settings

class VectorError(Exception):
    """Custom exception for vector database-related errors."""
    pass

class VectorService:
    """Service class for managing local vector storage using ChromaDB."""

    def __init__(self):
        try:
            # Initializes a persistent local database.
            # It will create a folder named "chroma_db" in your root directory.
            self.client = chromadb.PersistentClient(path="./chroma_db")

            # Gets an existing collection or creates a new one if it doesn't exist.
            # Using cosine similarity, wich os the standard for text embeddings.
            self.collection = self.client.get_or_create_collection(
                name="rag_documents",
                metadata={"hnsw:space": "cosine"}
            )

        except Exception as e:
            raise VectorError(f"Failed to initialize Vector DB: {str(e)}")

    def save_to_database(self, chunks: list[str], embeddings: list[list[float]]):
        """Saves text chunks and their corresponding embeddings to the database."""

        try:
            # ChromaDB requires a unique ID for every single chunk of text.
            # uuid.uuid4() generates a random, unique string ID for each piece.
            
            ids = [str(uuid.uuid4()) for _ in range(len(chunks))]

            self.collection.add(
                ids=ids,
                embeddings=embeddings,
                documents=chunks
            )

        except Exception as e:
            raise VectorError(f"Failed to save documents to Vector DB: {str(e)}")

    def search_similar(self, query_vector: list[float]) -> str:
        """Searches the database for chunks similar to the user's question."""

        try:
            # Query the database using the vector of the user's question
            # It returns the top 'k' results of defined in your settings

            results = self.collection.query(
                query_embeddings=[query_vector],
                n_results=settings.rag_top_k
            )

            # ChromaDB returns a dictionary. 'documents' contais a list of lists.
            # We check if there are results before proceeding
            
            if not results['documents'] or not results['documents'][0]:
                return ""

            # Join all the retrieved chunks into a single large string (the Context)
            # We separate them with two line breaks for better readability by the LLM
            
            context = "\n\n".join(results['documents'][0])
            return context

        except Exception as e:
            raise VectorError(f"Failed to search in VectorDB: {str(e)}")