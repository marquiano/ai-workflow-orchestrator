from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from api.classifier import classify_text

app = FastAPI(title="AI Workflow Orchestrator - Classification API")

class ClassificationRequest(BaseModel):
    text: str

@app.get("/")
def health_check():
    return {"status": "ok", "project": "AI Workflow Orchestrator"}

@app.post("/classify")
def classify(request: ClassificationRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    return classify_text(request.text)
