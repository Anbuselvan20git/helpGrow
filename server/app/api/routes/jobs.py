from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.core.database import get_db
from app.models.domain import Company, JobPosting
from app.schemas.intelligence import JobCreate, JobRead

router = APIRouter(prefix="/jobs", tags=["Curated & Crowdsourced Jobs"])


def _to_job_read(job: JobPosting) -> JobRead:
    return JobRead(
        id=job.id,
        company_name=job.company.name if job.company else "Unknown",
        title=job.title,
        role_family=job.role_family,
        source_portal=job.source_portal,
        apply_url=job.apply_url,
        location=job.location,
        min_yoe=job.min_yoe,
        max_yoe=job.max_yoe,
        allowed_grad_years=job.allowed_grad_years or [],
        required_skills=job.required_skills or [],
        preferred_skills=job.preferred_skills or [],
        is_crowdsourced=job.is_crowdsourced,
        peer_apply_count=job.peer_apply_count,
        ghost_risk_score=job.ghost_risk_score,
        created_at=job.created_at,
    )


@router.get("", response_model=list[JobRead])
def list_jobs(
    grad_year: int | None = Query(None, description="Filter strictly to jobs accepting this batch"),
    max_yoe: float | None = Query(None, description="Filter to jobs requiring <= this YoE"),
    crowdsourced_only: bool = Query(False),
    db: Session = Depends(get_db),
) -> list[JobRead]:
    """Return unpromoted, eligibility-validated jobs and peer-submitted openings."""
    stmt = (
        select(JobPosting)
        .options(joinedload(JobPosting.company))
        .order_by(JobPosting.ghost_risk_score.asc(), JobPosting.peer_apply_count.desc())
    )
    if crowdsourced_only:
        stmt = stmt.where(JobPosting.is_crowdsourced.is_(True))

    jobs = list(db.scalars(stmt).all())
    filtered: list[JobRead] = []
    for job in jobs:
        if grad_year is not None and job.allowed_grad_years:
            if grad_year not in job.allowed_grad_years:
                continue
        if max_yoe is not None and job.min_yoe > max_yoe:
            continue
        filtered.append(_to_job_read(job))
    return filtered


@router.post("", response_model=JobRead, status_code=201)
def submit_crowdsourced_job(
    payload: JobCreate, db: Session = Depends(get_db)
) -> JobRead:
    """Contribute a job from another portal into the shared peer-verified pool."""
    company = db.scalar(select(Company).where(Company.name.ilike(payload.company_name)))
    if not company:
        company = Company(name=payload.company_name)
        db.add(company)
        db.flush()

    job = JobPosting(
        company_id=company.id,
        title=payload.title,
        role_family=payload.role_family,
        source_portal=payload.source_portal,
        apply_url=payload.apply_url,
        location=payload.location,
        min_yoe=payload.min_yoe,
        max_yoe=payload.max_yoe,
        allowed_grad_years=payload.allowed_grad_years,
        required_skills=payload.required_skills,
        preferred_skills=payload.preferred_skills,
        is_crowdsourced=payload.is_crowdsourced,
        peer_apply_count=1,
    )
    db.add(job)
    db.commit()
    db.refresh(job)
    return _to_job_read(job)
