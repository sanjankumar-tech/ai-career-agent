
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from pypdf import PdfReader
from pathlib import Path
from services.resume_parser import parse_resume
import shutil
import uuid

app = FastAPI(title="AI Career Agent")

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


class CareerRequest(BaseModel):
    name: str
    skills: list[str]
    experience: int
    target_role: str


@app.get("/")
def home():
    return {"message": "AI Career Agent is running!"}


@app.post("/career/analyze")
def analyze_career(request: CareerRequest):
    return {
        "name": request.name,
        "skills": request.skills,
        "experience": request.experience,
        "target_role": request.target_role,
        "message": "Career analysis request received!"
    }


@app.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    file_path = UPLOAD_DIR / f"{uuid.uuid4().hex}.pdf"

    try:
        content = await file.read()

        if not content.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file"
            )

        if len(content) > 5 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="PDF must be smaller than 5 MB"
            )

        file_path.write_bytes(content)

        reader = PdfReader(str(file_path))

        if reader.is_encrypted:
            raise HTTPException(
                status_code=400,
                detail="Encrypted PDFs are not supported"
            )

        resume_text = ""

        for page in reader.pages:
            resume_text += page.extract_text() or ""

        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF"
            )

        extracted_data = parse_resume(resume_text)

        return {
            "message": "Resume analyzed successfully!",
            "filename": file.filename,
            "resume_data": extracted_data
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Could not process this PDF"
        )

    finally:
        await file.close()
        if file_path.exists():
            file_path.unlink()
