
from fastapi import FastAPI

from app.api.documents import router as documents_router
from app.core.config import settings


# Initialize the FastAPI application with project-specific metadata.
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Backend for the Adaptive Agentic RAG project.",
)

# Register API routers to organize application endpoints.
app.include_router(documents_router)


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    """
    Health check endpoint to verify that the backend service is running.

    Returns:
        dict: A simple status response indicating service availability.
    """
    return {"status": "ok"}
