from pydantic import BaseModel, Field

from app.schemas.common import TruthVerdict


class CandidateProfileInput(BaseModel):
    """Structured candidate resume & eligibility attributes."""

    graduation_year: int = Field(..., examples=[2025])
    years_of_experience: float = Field(0.0, ge=0.0, examples=[1.5])
    degree: str = Field(..., examples=["B.Tech Computer Science"])
    cgpa: float | None = Field(None, ge=0.0, le=10.0, examples=[8.2])
    skills: list[str] = Field(default_factory=list, examples=[["Python", "React", "PostgreSQL"]])
    location: str = Field("India", examples=["Bengaluru"])
    resume_text: str = Field("", description="Optional raw resume text for keyword/context scoring")


class JobRequirementsInput(BaseModel):
    """Structured job description constraints for deterministic + semantic matching."""

    title: str = Field(..., examples=["Software Engineer I (Backend)"])
    company_name: str = Field(..., examples=["FinStack"])
    allowed_grad_years: list[int] = Field(default_factory=list, examples=[[2025, 2026]])
    min_yoe: float = Field(0.0, ge=0.0)
    max_yoe: float | None = Field(None, ge=0.0)
    required_degrees: list[str] = Field(default_factory=list, examples=[["B.Tech", "B.E", "MCA"]])
    min_cgpa: float | None = Field(None, ge=0.0, le=10.0)
    required_skills: list[str] = Field(default_factory=list, examples=[["Python", "FastAPI", "PostgreSQL", "Docker"]])
    preferred_skills: list[str] = Field(default_factory=list, examples=[["Redis", "Kubernetes"]])
    jd_text: str = Field("", description="Raw job description text")


class FitCheckRequest(BaseModel):
    candidate: CandidateProfileInput
    job: JobRequirementsInput


class HardFilterCheck(BaseModel):
    rule: str
    passed: bool
    detail: str


class FitCheckResponse(BaseModel):
    verdict: TruthVerdict
    match_percentage: float
    shortlist_probability: float
    hard_filters_passed: bool
    hard_filter_checks: list[HardFilterCheck]
    matched_skills: list[str]
    missing_required_skills: list[str]
    missing_preferred_skills: list[str]
    truthful_reasons: list[str]
    action_items: list[str]


class ResumeParseResponse(BaseModel):
    char_count: int
    extracted_skills: list[str]
    detected_grad_year: int | None
    raw_text_preview: str
