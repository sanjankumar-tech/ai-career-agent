
from fastapi import FastAPI, UploadFile, File, HTTPException
from pypdf import PdfReader
from pathlib import Path
import shutil

app = FastAPI(title="AI Career Agent")

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.get("/")
def home():
    return {"message": "AI Career Agent is running!"}

@app.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    file_path = UPLOAD_DIR / "resume.pdf"

    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    reader = PdfReader(str(file_path))
    resume_text = ""

    for page in reader.pages:
        resume_text += page.extract_text() or ""

    return {
        "filename": file.filename,
        "message": "Resume uploaded successfully!",
        "extracted_text": resume_text
    }
