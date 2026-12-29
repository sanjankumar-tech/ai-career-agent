
from fastapi import FastAPI

app = FastAPI(
    title="AI Career Agent",
    description="AI-powered career assistance platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Career Agent!",
        "status": "Backend is working"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.get("/career")
def career():
    return {
        "project": "AI Career Agent",
        "features": [
            "Resume Analysis",
            "Job Matching",
            "Skill Recommendations"
        ]
    }
