from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel

from core.chunker import chunk_text
from config import MAX_UPLOAD_BYTES, is_demo_cleared, mark_demo_cleared
from routes.search import retriever  # reuse the same retriever instance

router = APIRouter()


class TextUploadRequest(BaseModel):
    text: str


@router.post("/upload/text")
def upload_text(request: TextUploadRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    if len(request.text.encode("utf-8")) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="Text exceeds maximum upload size")

    chunks = chunk_text(request.text)

    is_first = not is_demo_cleared()
    retriever.add_user_documents(chunks, is_first_upload=is_first)
    if is_first:
        mark_demo_cleared()

    return {
        "message": f"Added {len(chunks)} chunks to knowledge base",
        "total_documents": retriever.collection.count()
    }


@router.post("/upload/file")
async def upload_file(file: UploadFile = File(...)):
    filename = file.filename or ""
    if not filename.lower().endswith((".txt", ".md")):
        raise HTTPException(status_code=400, detail="Only .txt and .md files are supported")

    content = await file.read()
    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="File exceeds maximum upload size")

    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="File must be valid UTF-8 text")

    if not text.strip():
        raise HTTPException(status_code=400, detail="Uploaded file is empty")

    chunks = chunk_text(text)

    is_first = not is_demo_cleared()
    retriever.add_user_documents(chunks, is_first_upload=is_first)
    if is_first:
        mark_demo_cleared()

    return {
        "message": f"Added {len(chunks)} chunks from {filename}",
        "total_documents": retriever.collection.count()
    }