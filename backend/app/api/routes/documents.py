import json
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.ingestion.pdf_loader import extract_text_from_pdf
from app.ingestion.text_chunker import chunk_document
from app.retrieval.vector_store import store_chunks, delete_document_chunks


router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"]
)
@router.get("/")
def get_documents():
    if not METADATA_FILE.exists():
        return []

    with open(METADATA_FILE, "r") as f:
        return json.load(f)

# Directory for uploaded PDFs
UPLOAD_DIR = Path(__file__).resolve().parents[3] / "data" / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
METADATA_FILE = UPLOAD_DIR / "metadata.json"

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    # 1. Validate file extension
    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    # 2. Generate a unique document ID
    document_id = str(uuid4())

    # 3. Create a unique file path
    file_path = UPLOAD_DIR / f"{document_id}.pdf"

    try:
        # 4. Save uploaded PDF
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty."
            )

        if len(content) > 20 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="PDF size cannot exceed 20 MB."
            )

        file_path.write_bytes(content)

        # 5. Extract text from PDF
        pages = extract_text_from_pdf(str(file_path))

        # 6. Split extracted text into chunks
        chunks = chunk_document(pages)

        # 7. Generate embeddings and store chunks
        storage_result = store_chunks(
            chunks=chunks,
            document_id=document_id
        )
        # Save document metadata
        documents = []

        if METADATA_FILE.exists():
           with open(METADATA_FILE, "r") as f:
              documents = json.load(f)

        documents.append({
        "document_id": document_id,
        "filename": file.filename,
        "total_pages": len(pages),
        "total_chunks": storage_result["stored_chunks"]
      })

        with open(METADATA_FILE, "w") as f:
         json.dump(documents, f, indent=4)

        # 8. Return upload response
        return {
            "message": "Document uploaded and processed successfully.",
            "document_id": document_id,
            "filename": file.filename,
            "total_pages": len(pages),
            "total_chunks": storage_result["stored_chunks"]
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(error)}"
        ) from error

    finally:
        await file.close()
@router.delete("/{document_id}")
def delete_document(document_id: str):

    # 1. Delete chunks from ChromaDB
    delete_document_chunks(document_id)

    # 2. Delete the uploaded PDF
    file_path = UPLOAD_DIR / f"{document_id}.pdf"

    if file_path.exists():
        file_path.unlink()

    # 3. Delete document metadata
    documents = []

    if METADATA_FILE.exists():
        with open(METADATA_FILE, "r") as f:
            documents = json.load(f)

    updated_documents = [
        doc for doc in documents
        if doc["document_id"] != document_id
    ]

    with open(METADATA_FILE, "w") as f:
        json.dump(updated_documents, f, indent=4)

    return {
        "message": "Document deleted successfully.",
        "document_id": document_id
    }