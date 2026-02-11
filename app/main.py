from fastapi import FastAPI
from app.routes import resume, jobs

app = FastAPI(title="AI Resume Analyzer")

app.include_router(resume.router)
app.include_router(jobs.router)
