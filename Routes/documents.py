import os
import shutil
from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from services.rag import RagService

router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"],
)

class DocumentResponse(BaseModel):
    message: str

rag_service = RagService()

@router.post("/upload", response_model=DocumentResponse)
async def upload_document(file: UploadFile = File(...)):
    """Receives a PDF file, saves it temporarity, exctracts the text, creates embeddings, and stores them in the local Vector DB (ChromaDB)."""

    #1. Validation: Check if it is actually a PDF
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")

    #2. Define a temporary path to save the file locally
    temp_file_path = f"temp_{file.filename}"

    try:
        #3. Save the file to disk so LangChain (PyPDFLoader) can read it
        with open(temp_file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        #4. Call Pipeline 1 from RagService
        # This will read, chunk, embed, and save to ChromaDB
        rag_service.process_new_document(temp_file_path)

        return DocumentResponse(message=f"Document {file.filename} processed and saved successfully.")

    finally:
        #5. Cleanup: Always delete the temporary files after processing, even if an error occurs during the process.
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)