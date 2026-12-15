from datetime import datetime
from pydantic import BaseModel, Field


class JobCreate(BaseModel):
    company_name: str
    title: str
    role_family: str = "Engineering"
    source_portal: str = "Career Portal"
    apply_url: str | None = None
    location: str = "Remote / Hybrid"
    min_yoe: float = 0.0
    max_yoe: float | None = None
    allowed_grad_years: list[int] = Field(default_factory=list)
    required_skills: list[str] = Field(default_factory=list)
    preferred_skills: list[str] = Field(default_factory=list)
    is_crowdsourced: bool = True


class JobRead(BaseModel):
    id: str
    company_name: str
    title: str
    role_family: str
    source_portal: str
    apply_url: str | None
    location: str
    min_yoe: float
    max_yoe: float | None
    allowed_grad_years: list[int]
    required_skills: list[str]
    preferred_skills: list[str]
    is_crowdsourced: bool
    peer_apply_count: int
    ghost_risk_score: float
    created_at: datetime


class InterviewExperienceRead(BaseModel):
    id: str
    role_title: str
    hiring_track: str
    batch_year: int
    verdict: str
    difficulty: str
    rounds: list[dict]
    takeaways: str

    model_config = {"from_attributes": True}


class SalaryReportRead(BaseModel):
    id: str
    role_title: str
    experience_band: str
    location: str
    currency: str
    base_annual: int
    bonus_annual: int
    equity_annual: int
    role_reality_summary: str

    model_config = {"from_attributes": True}


class CompanyDossierRead(BaseModel):
    id: str
    name: str
    domain: str | None
    business_model: str | None
    revenue_summary: str | None
    employee_count: int | None
    fresher_friendly_score: float | None
    tech_stack: list[str]
    workforce_breakdown: dict
    interview_experiences: list[InterviewExperienceRead] = Field(default_factory=list)
    salary_reports: list[SalaryReportRead] = Field(default_factory=list)
