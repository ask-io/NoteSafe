from fastapi import APIRouter, Depends, HTTPException
from pathlib import Path

router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"]
)

@router.post("/upload")
async def upload_document(file:UploadFile = File(...)):
    return{
        "filename": file.filename,
        "content_type": file.content_type
    }