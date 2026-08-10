# 🧠 RAG Chatbot API - Retrieval-Augmented Generation

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=google%20gemini&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6F00?style=for-the-badge&logo=chroma&logoColor=white)

A robust, scalable, and locally-hosted backend API for a Retrieval-Augmented Generation (RAG) Chatbot. This project allows users to upload PDF documents and ask questions about their content. The system leverages **Google's Gemini API** for both embeddings and response generation, while utilizing **ChromaDB** as a local vector database for fast, offline similarity search.

---

## 📖 What is a RAG Chatbot?

LLMs (Large Language Models) like Gemini or ChatGPT are incredibly smart, but they have two limitations: they don't know your private data, and they can sometimes hallucinate answers.

**RAG (Retrieval-Augmented Generation)** solves this by combining two processes:

1. **Retrieval:** When you ask a question, the system searches a private vector database (containing your uploaded PDFs) for the most relevant paragraphs.
2. **Augmented Generation:** It injects those specific paragraphs into the LLM's prompt and strictly instructs the AI to generate an answer _based only_ on that provided context.

The result? Highly accurate, context-aware answers without hallucinations.

---

## 🏗️ Architecture & Project Structure

The project follows a clean architecture pattern, separating routing, business logic (services), and configurations.

```text
📦 RAG-CHATBOT
 ┣ 📂 config
 ┃ ┗ 📜 config.py               # Centralized Pydantic settings & environment variables
 ┣ 📂 Routes
 ┃ ┣ 📜 chat.py                 # Endpoints for interacting with the AI
 ┃ ┗ 📜 documents.py            # Endpoints for uploading and processing PDFs
 ┣ 📂 services
 ┃ ┣ 📜 chunk.py                # Service for splitting text into overlapping chunks
 ┃ ┣ 📜 embedding.py            # Connects to Gemini API to generate 768-dimensional vectors
 ┃ ┣ 📜 llm.py                  # Connects to Gemini Flash for prompt engineering and generation
 ┃ ┣ 📜 pdf.py                  # Extracts plain text from uploaded PDF files
 ┃ ┣ 📜 rag.py                  # The Orchestrator: ties all services together into pipelines
 ┃ ┗ 📜 vector.py               # Manages local ChromaDB instance (storage & cosine similarity search)
 ┣ 📜 .env                      # Environment variables (Ignored by Git)
 ┣ 📜 exception_handlers.py     # Global error interceptors for clean JSON responses
 ┣ 📜 main.py                   # FastAPI application entry point & CORS configuration
 ┗ 📜 README.md                 # Project documentation
```

### 🧩 Core Services Breakdown

- **`RagService` (The Orchestrator):** Manages the two main pipelines of the application:
  - _Pipeline 1 (Ingestion):_ Read PDF ➔ Split to Chunks ➔ Generate Embeddings ➔ Save to Vector DB.
  - _Pipeline 2 (Query):_ Embed User Question ➔ Search Vector DB ➔ Generate Grounded Answer via LLM.
- **`ChunkService`:** Ensures documents are broken down into manageable pieces (`chunk_size`) with a defined `chunk_overlap` to maintain contextual continuity between paragraphs.
- **`EmbeddingService`:** Uses `gemini-embedding-001` to convert text chunks into numerical representations (vectors).
- **`LLMService`:** Uses `gemini-3.1-flash-lite` with a strict system prompt to ensure the AI only answers based on the retrieved context.
- **`VectorService`:** Implements a persistent local **ChromaDB** database using Cosine Similarity to find the most relevant chunks for a given query.
- **`Exception Handlers`:** Custom middleware to catch internal errors (like API failures) and return graceful `502 Bad Gateway` or `500 Internal Server Error` JSON responses instead of crashing the server.

---

## 🚀 Getting Started (Running Locally)

To run this full-stack application on your machine, you will need to start both the backend and the frontend in separate terminal windows.

### 1. Prerequisites
*   Python 3.10+ installed.
*   Node.js (v18+) and npm installed.
*   A free Google Gemini API Key (get it at [Google AI Studio](https://aistudio.google.com/)).

### 2. Clone the Repository

```bash
git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
cd your-repo-name
```

### 3. Create a Virtual Environment & Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate
# Activate it (Mac/Linux)
source venv/bin/activate

# Install required packages
pip install fastapi uvicorn pydantic pydantic-settings google-generativeai pypdf chromadb python-multipart
```

### 4. Configure Environment Variables

Create a file named `.env` in the root folder of the project and add your Gemini API Key:

```env
GEMINI_API_KEY="your_actual_api_key_here"
```

_Note: The system automatically reads this file securely using Pydantic Settings._

### 5. Start the Server

```bash
uvicorn main:app --reload
```

You should see a message confirming the application startup is complete. The server will run at `http://127.0.0.1:8000`.

---

## 🧪 How to Test the API (Swagger UI)

FastAPI automatically generates an interactive documentation page. You don't need a frontend or Postman to test the backend.

1. Open your browser and go to: **`http://localhost:8000/docs`**
2. **Upload a Document:**
   - Find the `POST /api/documents/upload` route.
   - Click **Try it out**.
   - Upload a small PDF file and click **Execute**.
   - Wait for the `200 OK` response confirming the file was processed and vectorized locally.
3. **Ask a Question:**
   - Find the `POST /api/chat/send_message` route.
   - Click **Try it out**.
   - Edit the Request Body JSON to ask a question related to the uploaded PDF:
     ```json
     {
       "question": "What is the main topic of the document?"
     }
     ```
   - Click **Execute**. The LLM will return a highly accurate answer based on your document!

---

## 🛠️ Next Steps / Roadmap

- [x] Build robust RAG Backend architecture.
- [x] Implement local vector storage for zero-latency lookups.
- [ ] Build an interactive, premium Web Interface (Frontend) using Next.js and Tailwind CSS (Coming soon).

---

_Built with precision and focus on software engineering best practices._
