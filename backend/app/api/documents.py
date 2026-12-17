from fastapi import APIRouter, File, UploadFile, HTTPException
from pathlib import Path
import uuid

router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"]
)

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    filename = file.filename or ""
    extension = Path(filename).suffix.lower()

    if extension not in (".pdf", ".txt", ".docx"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF, TXT, and DOCX files are supported."
        )

    content = await file.read(MAX_FILE_SIZE + 1)

    if not content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 25 MB."
        )

    document_id = uuid.uuid4().hex
    stored_filename = f"{document_id}{extension}"

    file_path = UPLOAD_DIR / stored_filename
    file_path.write_bytes(content)

    return {
        "document_id": document_id,
        "filename": filename,
        "stored_filename": stored_filename,
        "size_bytes": len(content),
        "message": "Document uploaded successfully."
    }

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 25 * 1024 * 1024  # 25 MB