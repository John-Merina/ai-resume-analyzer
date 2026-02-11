from fastapi import APIRouter, UploadFile, File
from app.services.parser import parse_resume
from app.services.matcher import match_jobs

router = APIRouter(prefix="/jobs", tags=["Jobs"])

@router.post("/recommend")
async def recommend_jobs(file: UploadFile = File(...)):
    text = parse_resume(file)
    scores = match_jobs(text)
    return {"job_scores": scores}
