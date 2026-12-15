from datetime import datetime
from pydantic import BaseModel, Field

from app.schemas.common import ApplicationStage


class ApplicationCreate(BaseModel):
    company_name: str
    role_title: str
    role_family: str = "Engineering"
    portal: str = "LinkedIn"
    stage: ApplicationStage = ApplicationStage.APPLIED
    channel: str = "Cold Apply"
    resume_version: str = "v1_default"
    truth_match_score: float | None = Field(None, ge=0.0, le=100.0)
    truth_verdict: str | None = None
    disqualifier_reasons: list[str] = Field(default_factory=list)
    notes: str = ""


class ApplicationUpdate(BaseModel):
    stage: ApplicationStage | None = None
    channel: str | None = None
    notes: str | None = None
    truth_match_score: float | None = None
    truth_verdict: str | None = None


class ApplicationRead(BaseModel):
    id: str
    company_name: str
    role_title: str
    role_family: str
    portal: str
    stage: str
    channel: str
    resume_version: str
    truth_match_score: float | None
    truth_verdict: str | None
    disqualifier_reasons: list[str]
    notes: str
    created_at: datetime

    model_config = {"from_attributes": True}


class TrackerAnalyticsResponse(BaseModel):
    total_applications: int
    by_stage: dict[str, int]
    by_portal: dict[str, int]
    by_channel: dict[str, int]
    referral_conversion_rate: float
    cold_conversion_rate: float
