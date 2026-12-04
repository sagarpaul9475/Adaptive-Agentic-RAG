
import logging

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.models.document import DocumentListResponse, DocumentMetadata
from app.services.document_store import delete_document, ingest_upload, list_documents

# Initialize the application logger for tracking document-related operations and errors.
logger = logging.getLogger(__name__)

# Define the API router for document management endpoints.
router = APIRouter(prefix="/api/documents", tags=["documents"])


@router.post("/upload", response_model=DocumentMetadata)
async def upload_document(file: UploadFile = File(...)) -> DocumentMetadata:
    """
    Upload and ingest a document into the system.

    Validates the uploaded file and delegates the ingestion process
    to the document store service. Returns the generated document metadata.
    """
    try:
        return await ingest_upload(file)

    # Handle invalid files or input validation errors.
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    # Log unexpected ingestion failures and return an internal server error.
    except Exception as exc:
        logger.exception("Document ingestion failed for file: %s", file.filename)
        raise HTTPException(status_code=500, detail="Document ingestion failed") from exc


@router.get("", response_model=DocumentListResponse)
def get_documents() -> DocumentListResponse:
    """
    Retrieve the list of documents currently stored in the system.

    Returns document metadata in the predefined response format.
    """
    return DocumentListResponse(documents=list_documents())


@router.delete("/{document_id}")
def remove_document(document_id: str) -> dict[str, str]:
    """
    Delete a document from the system using its unique identifier.

    Returns a 404 response if the requested document does not exist.
    """
    if not delete_document(document_id):
        raise HTTPException(status_code=404, detail="Document not found")

    return {"status": "deleted", "document_id": document_id}
