# 🧠 RAG Chatbot - Full-Stack AI Application

![Next.js](https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=google%20gemini&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6F00?style=for-the-badge&logo=chroma&logoColor=white)

A robust, scalable, and locally-hosted Full-Stack application for a Retrieval-Augmented Generation (RAG) Chatbot. This project allows users to upload PDF documents and ask questions about their content through a clean, responsive web interface. The system leverages **Google's Gemini API** for both embeddings and response generation, while utilizing **ChromaDB** as a local vector database for fast, offline similarity search.

## 🚀 Live Demo

You can access the live application and API documentation through the links below:

- **Frontend App (Vercel):** [https://rag-chatbot-mocha-omega.vercel.app/](https://rag-chatbot-mocha-omega.vercel.app/)
- **Backend API Docs (Render):** [https://rag-chatbot-yhfb.onrender.com/docs](https://rag-chatbot-yhfb.onrender.com/docs)

> **⚠️ Note on Performance:** This project is hosted on free-tier services. If the backend has been inactive, it might experience a short "cold start" (taking up to 30s to respond the first time). Once awake, it runs smoothly!

---

## 📖 What is a RAG Chatbot?

LLMs (Large Language Models) like Gemini or ChatGPT are incredibly smart, but they have two limitations: they don't know your private data, and they can sometimes hallucinate answers.

**RAG (Retrieval-Augmented Generation)** solves this by combining two processes:

1. **Retrieval:** When you ask a question, the system searches a private vector database (containing your uploaded PDFs) for the most relevant paragraphs.
2. **Augmented Generation:** It injects those specific paragraphs into the LLM's prompt and strictly instructs the AI to generate an answer _based only_ on that provided context.

The result? Highly accurate, context-aware answers without hallucinations.

---

## 🏗️ Architecture & Project Structure

The project follows a decoupled Monorepo pattern, separating the frontend UI, backend routing, business logic (services), and configurations.

```text
📦 RAG-CHATBOT
 ┣ 📂 frontend                  # Next.js Application (The UI and API Bridge)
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
 ┃ ┗ 📜 vector.py               # Manages local ChromaDB instance (storage & search)
 ┣ 📜 .env                      # Environment variables (Ignored by Git)
 ┣ 📜 .gitignore                # Unified git ignore rules for Python and Node.js
 ┣ 📜 exception_handlers.py     # Global error interceptors for clean JSON responses
 ┣ 📜 main.py                   # FastAPI application entry point & CORS configuration
 ┗ 📜 README.md                 # Project documentation
```

### 🧩 Core Services Breakdown

- **`RagService` (The Orchestrator):** Manages the two main pipelines. Pipeline 1 (Ingestion) reads the PDF, splits it into chunks, generates embeddings, and saves them to the Vector DB. Pipeline 2 (Query) embeds the user question, searches the Vector DB, and generates a grounded answer via the LLM.
- **`ChunkService`:** Ensures documents are broken down into manageable pieces (`chunk_size`) with a defined `chunk_overlap` to maintain contextual continuity between paragraphs.
- **`EmbeddingService`:** Uses `gemini-embedding-001` to convert text chunks into numerical representations (vectors).
- **`LLMService`:** Uses `gemini-3.1-flash-lite` with a strict system prompt to ensure the AI only answers based on the retrieved context.
- **`VectorService`:** Implements a persistent local **ChromaDB** database using Cosine Similarity to find the most relevant chunks for a given query.
- **`Exception Handlers`:** Custom middleware to catch internal errors (like API failures) and return graceful `502 Bad Gateway` or `500 Internal Server Error` JSON responses.

---

## 🚀 Getting Started (Running Locally)

To run this full-stack application on your machine, you will need to start both the backend and the frontend in separate terminal windows.

### 1. Prerequisites

- Python 3.10+ installed.
- Node.js (v18+) and npm installed.
- A free Google Gemini API Key (get it at [Google AI Studio](https://aistudio.google.com/)).

### 2. Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 3. Setup the Backend (Terminal 1)

```bash
# Create and activate virtual environment
python -m venv venv
# Activate it (Windows): venv\Scripts\activate
# Activate it (Mac/Linux): source venv/bin/activate

# Install required packages
pip install fastapi uvicorn pydantic pydantic-settings google-generativeai pypdf chromadb python-multipart

# Create a .env file in the root folder and add your Gemini API Key:
# GEMINI_API_KEY="your_actual_api_key_here"

# Start the Server
uvicorn main:app --reload
```

_The backend API will run at `[http://127.0.0.1:8000](http://127.0.0.1:8000)`_

### 4. Setup the Frontend (Terminal 2)

```bash
# Open a new terminal and navigate to the frontend folder
cd frontend

# Install Node dependencies
npm install

# Start the Next.js development server
npm run dev
```

_The frontend UI will run at `http://localhost:3000`_

---

## 💻 How to Use the Application

1. Open your browser and navigate to **`http://localhost:3000`**.
2. **Knowledge Base:** Use the sidebar to attach a PDF document and click "Add to Memory". Wait for the success confirmation.
3. **Chat:** Type your questions in the main chat area. The AI will analyze the document and provide accurate answers based strictly on the uploaded content.

---

## 🧪 How to Test the API Directly (Swagger UI)

FastAPI automatically generates an interactive documentation page if you want to test the backend without the frontend.

1. Open your browser and go to: **`http://localhost:8000/docs`**
2. **Upload a Document:** Find the `POST /api/documents/upload` route, click **Try it out**, upload a small PDF file, and click **Execute**. Wait for the `200 OK` response.
3. **Ask a Question:** Find the `POST /api/chat/send_message` route, click **Try it out**, edit the Request Body JSON with your question, and click **Execute**.

---

## 🛠️ Next Steps / Roadmap

- [x] Build robust RAG Backend architecture.
- [x] Implement local vector storage for zero-latency lookups.
- [x] Build an interactive, premium Web Interface (Frontend) using Next.js and Tailwind CSS.
- [x] Put the project online.

---

_Built with precision and focus on software engineering best practices._
