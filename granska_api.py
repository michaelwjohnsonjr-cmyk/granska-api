from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/recognize")
async def recognize(
    file: UploadFile = File(...),
    store: str = Form(""),
    section: str = Form(""),
    user: str = Form(""),
):
    return {
        "status": "received",
        "filename": file.filename,
        "store": store,
        "section": section,
        "user": user,
        "message": "Recognition API is live. YOLO/CLIP can be added next."
    }
