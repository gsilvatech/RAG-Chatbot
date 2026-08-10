from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Routes import chat, documents
from exception_handlers import add_exception_handlers

# Initializes the FastAPI application
app = FastAPI(
    title="RAG Chatbot API",
    description="Backend API for Document Processing and AI Chat - Built by Gabriel",
    version="1.0.0"
)

origins = [
    "http://localhost:3000",           
    "https://rag-chatbot-mocha-omega.vercel.app/",
]

# CORS Setup: Crucial for allowing Frontend to communicate with this Backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register custom exception handlers (The shield)
add_exception_handlers(app)

# Include the Routers (Connectign the pipes)
app.include_router(chat.router)
app.include_router(documents.router)

# Health Check Route
@app.get("/")
async def root():
    """Simple endpoint to verify if the server is running."""
    return {"message": "RAG Chatbot API is up and running!"}