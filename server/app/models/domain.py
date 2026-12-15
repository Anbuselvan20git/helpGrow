from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import (
    JSON,
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


def _uuid() -> str:
    return str(uuid4())


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Company(Base):
    """Canonical company profile & intelligence entity."""

    __tablename__ = "companies"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    name: Mapped[str] = mapped_column(String(160), unique=True, index=True)
    domain: Mapped[str | None] = mapped_column(String(160), nullable=True)
    business_model: Mapped[str | None] = mapped_column(Text, nullable=True)
    revenue_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    employee_count: Mapped[int | None] = mapped_column(Integer, nullable=True)
    fresher_friendly_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    tech_stack: Mapped[list[str]] = mapped_column(JSON, default=list)
    workforce_breakdown: Mapped[dict] = mapped_column(JSON, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)

    jobs: Mapped[list["JobPosting"]] = relationship(back_populates="company")
    interview_experiences: Mapped[list["InterviewExperience"]] = relationship(
        back_populates="company"
    )
    salary_reports: Mapped[list["SalaryReport"]] = relationship(back_populates="company")


class JobPosting(Base):
    """Unified job posting aggregated from ATS feeds, portals, or peer submissions."""

    __tablename__ = "job_postings"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id"), index=True)
    title: Mapped[str] = mapped_column(String(200), index=True)
    role_family: Mapped[str] = mapped_column(String(80), default="Engineering")
    source_portal: Mapped[str] = mapped_column(String(80), default="Career Portal")
    apply_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    location: Mapped[str] = mapped_column(String(120), default="Remote / Hybrid")
    min_yoe: Mapped[float] = mapped_column(Float, default=0.0)
    max_yoe: Mapped[float | None] = mapped_column(Float, nullable=True)
    allowed_grad_years: Mapped[list[int]] = mapped_column(JSON, default=list)
    required_skills: Mapped[list[str]] = mapped_column(JSON, default=list)
    preferred_skills: Mapped[list[str]] = mapped_column(JSON, default=list)
    required_degrees: Mapped[list[str]] = mapped_column(JSON, default=list)
    min_cgpa: Mapped[float | None] = mapped_column(Float, nullable=True)
    description_raw: Mapped[str] = mapped_column(Text, default="")
    is_crowdsourced: Mapped[bool] = mapped_column(Boolean, default=False)
    peer_apply_count: Mapped[int] = mapped_column(Integer, default=0)
    ghost_risk_score: Mapped[float] = mapped_column(Float, default=0.0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)

    company: Mapped[Company] = relationship(back_populates="jobs")
    applications: Mapped[list["Application"]] = relationship(back_populates="job")


class Application(Base):
    """Tracked job application with stage, channel, and truth-engine score."""

    __tablename__ = "applications"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    job_id: Mapped[str | None] = mapped_column(ForeignKey("job_postings.id"), nullable=True)
    company_name: Mapped[str] = mapped_column(String(160), index=True)
    role_title: Mapped[str] = mapped_column(String(200), index=True)
    role_family: Mapped[str] = mapped_column(String(80), default="Engineering")
    portal: Mapped[str] = mapped_column(String(80), default="LinkedIn")
    stage: Mapped[str] = mapped_column(String(40), default="Saved", index=True)
    channel: Mapped[str] = mapped_column(String(40), default="Cold Apply")
    resume_version: Mapped[str] = mapped_column(String(80), default="v1_default")
    truth_match_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    truth_verdict: Mapped[str | None] = mapped_column(String(40), nullable=True)
    disqualifier_reasons: Mapped[list[str]] = mapped_column(JSON, default=list)
    notes: Mapped[str] = mapped_column(Text, default="")
    applied_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)

    job: Mapped[JobPosting | None] = relationship(back_populates="applications")
    referrals: Mapped[list["ReferralOutreach"]] = relationship(back_populates="application")


class Connection(Base):
    """LinkedIn / network contact tracked for referral outreach."""

    __tablename__ = "connections"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    full_name: Mapped[str] = mapped_column(String(140))
    company_name: Mapped[str] = mapped_column(String(160), index=True)
    role_title: Mapped[str] = mapped_column(String(160), default="")
    relationship_type: Mapped[str] = mapped_column(String(60), default="2nd-Degree")
    linkedin_url: Mapped[str | None] = mapped_column(String(400), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)

    outreach_records: Mapped[list["ReferralOutreach"]] = relationship(
        back_populates="connection"
    )


class ReferralOutreach(Base):
    """Referral ask status linked to a connection and optional application."""

    __tablename__ = "referral_outreaches"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    connection_id: Mapped[str] = mapped_column(ForeignKey("connections.id"), index=True)
    application_id: Mapped[str | None] = mapped_column(
        ForeignKey("applications.id"), nullable=True
    )
    target_role: Mapped[str] = mapped_column(String(180))
    status: Mapped[str] = mapped_column(String(40), default="To Ask", index=True)
    replied: Mapped[bool] = mapped_column(Boolean, default=False)
    referred: Mapped[bool] = mapped_column(Boolean, default=False)
    messaged_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)

    connection: Mapped[Connection] = relationship(back_populates="outreach_records")
    application: Mapped[Application | None] = relationship(back_populates="referrals")


class InterviewExperience(Base):
    """Structured selection rounds & interview reports from placed candidates."""

    __tablename__ = "interview_experiences"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id"), index=True)
    role_title: Mapped[str] = mapped_column(String(180))
    hiring_track: Mapped[str] = mapped_column(String(60), default="On-Campus")
    batch_year: Mapped[int] = mapped_column(Integer, default=2025)
    verdict: Mapped[str] = mapped_column(String(40), default="Selected")
    difficulty: Mapped[str] = mapped_column(String(30), default="Medium")
    rounds: Mapped[list[dict]] = mapped_column(JSON, default=list)
    takeaways: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)

    company: Mapped[Company] = relationship(back_populates="interview_experiences")


class SalaryReport(Base):
    """Normalized compensation and day-to-day role clarity report."""

    __tablename__ = "salary_reports"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id"), index=True)
    role_title: Mapped[str] = mapped_column(String(180))
    experience_band: Mapped[str] = mapped_column(String(60), default="0-1 YoE (Fresher)")
    location: Mapped[str] = mapped_column(String(100), default="Bengaluru")
    currency: Mapped[str] = mapped_column(String(10), default="INR")
    base_annual: Mapped[int] = mapped_column(Integer)
    bonus_annual: Mapped[int] = mapped_column(Integer, default=0)
    equity_annual: Mapped[int] = mapped_column(Integer, default=0)
    role_reality_summary: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)

    company: Mapped[Company] = relationship(back_populates="salary_reports")
