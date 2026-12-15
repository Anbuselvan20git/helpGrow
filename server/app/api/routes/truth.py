from fastapi import APIRouter, File, HTTPException, UploadFile

from app.schemas.truth_engine import (
    FitCheckRequest,
    FitCheckResponse,
    ResumeParseResponse,
)
from app.services.resume_parser import parse_resume_bytes
from app.services.truth_engine import evaluate_candidate_fit

router = APIRouter(prefix="/truth", tags=["Truth & Resume Engine"])


@router.post("/check", response_model=FitCheckResponse)
def check_candidate_fit(payload: FitCheckRequest) -> FitCheckResponse:
    """Evaluate hard eligibility gates and skill match % with honest reasons."""
    return evaluate_candidate_fit(payload.candidate, payload.job)


@router.post("/parse-resume", response_model=ResumeParseResponse)
async def parse_resume(file: UploadFile = File(...)) -> ResumeParseResponse:
    """Extract raw text, detected skills, and graduation year from an uploaded PDF resume."""
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF resumes are supported right now.")
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    return parse_resume_bytes(content)
