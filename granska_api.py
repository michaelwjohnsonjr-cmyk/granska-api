"""
Granska API — capture upload + recognition
"""

import uuid
from pathlib import Path

from fastapi import FastAPI, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

app = FastAPI(title="Granska API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = Path("/tmp/granska_uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

files_db = {}


@app.get("/health")
def health():
    return {"status": "ok", "files": len(files_db)}


@app.post("/upload")
async def upload(
    file: UploadFile = File(...),
    section: str = Form("1"),
    notes: str = Form(""),
    user: str = Form(""),
    store: str = Form(""),
    sku: str = Form(""),
):
    file_id = str(uuid.uuid4())[:8]
    ext = Path(file.filename or "file").suffix or ".bin"
    save_name = f"{file_id}{ext}"
    save_path = UPLOAD_DIR / save_name

    content = await file.read()
    save_path.write_bytes(content)

    files_db[file_id] = {
        "id": file_id,
        "name": file.filename,
        "path": str(save_path),
        "section": section,
        "notes": notes,
        "user": user,
        "store": store,
        "sku": sku,
        "size": len(content),
        "type": file.content_type or "application/octet-stream",
    }
    return {"id": file_id, "status": "saved", "section": section, "sku": sku}


@app.get("/files")
def list_files():
    return list(files_db.values())


@app.get("/files/{file_id}")
def get_file(file_id: str):
    info = files_db.get(file_id)
    if not info:
        return {"error": "not found"}
    return FileResponse(info["path"], media_type=info["type"], filename=info["name"])


@app.post("/recognize")
async def recognize(file: UploadFile = File(...), section: str = Form("")):
    return {
        "status": "received",
        "filename": file.filename,
        "section": section,
        "message": "Recognition queued",
    }
