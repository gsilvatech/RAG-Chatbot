from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from services.embedding import EmbeddingError
from services.llm import LLMError

def add_exception_handlers(app: FastAPI):
    """Registers global exception handlers for the FastAPI application."""

    @app.exception_handler(EmbeddingError)
    async def embedding_exception_handler(request: Request, exc: EmbeddingError):

        #Logging for the developer terminal
        print(f"Embedding Error intercepted: {exc}")

        #Response for the client
        return JSONResponse(
            status_code=502, #Bad Gateway (Error in external API)
            content={
                "message": "Unable to process the text at this time.",
                "details": str(exc)
            },
        )

    @app.exception_handler(LLMError)
    async def llm_exception_handler(request: Request, exc: LLMError):

        #Logging for the developer terminal
        print(f"LLM Error intercepted: {exc}")

        #Response for the client
        return JSONResponse(
            status_code=502, #Bad Gateway (Error in external API)
            content={
                "message": "The assistant is currently unavailable.",
                "details": str(exc)
            },
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):

        #Fallback for any unhandled critical errors
        print(f"Unhandled Critical Error: {exc}")

        return JSONResponse(
            status_code=500,
            content={
                "message": "An internal server error occurred."
            },
        )