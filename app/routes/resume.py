from fastapi import APIRouter, UploadFile, File
from app.services.parser import parse_resume
from app.services.skill_extractor import extract_skills

router = APIRouter(prefix="/resume", tags=["Resume"])

@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    text = parse_resume(file)
    return {"resume_text": text}


@router.post("/skills")
async def get_skills(file: UploadFile = File(...)):
    text = parse_resume(file)
    skills = extract_skills(text)
    return {"skills": skills}
