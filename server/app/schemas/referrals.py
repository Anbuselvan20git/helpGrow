from datetime import datetime
from pydantic import BaseModel


class ConnectionCreate(BaseModel):
    full_name: str
    company_name: str
    role_title: str = ""
    relationship_type: str = "2nd-Degree"
    linkedin_url: str | None = None


class ConnectionRead(BaseModel):
    id: str
    full_name: str
    company_name: str
    role_title: str
    relationship_type: str
    linkedin_url: str | None
    created_at: datetime

    model_config = {"from_attributes": True}


class ReferralOutreachCreate(BaseModel):
    connection_id: str
    application_id: str | None = None
    target_role: str
    status: str = "Messaged"
    replied: bool = False
    referred: bool = False


class ReferralOutreachRead(BaseModel):
    id: str
    connection_id: str
    application_id: str | None
    target_role: str
    status: str
    replied: bool
    referred: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class ReferralAnalyticsResponse(BaseModel):
    total_outreach: int
    total_replied: int
    total_referred: int
    reply_rate_pct: float
    referral_rate_pct: float
