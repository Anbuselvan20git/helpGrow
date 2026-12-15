from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.core.database import get_db
from app.models.domain import Company
from app.schemas.intelligence import (
    CompanyDossierRead,
    InterviewExperienceRead,
    SalaryReportRead,
)

router = APIRouter(prefix="/companies", tags=["Company & Interview Intelligence"])


def _to_dossier(company: Company) -> CompanyDossierRead:
    return CompanyDossierRead(
        id=company.id,
        name=company.name,
        domain=company.domain,
        business_model=company.business_model,
        revenue_summary=company.revenue_summary,
        employee_count=company.employee_count,
        fresher_friendly_score=company.fresher_friendly_score,
        tech_stack=company.tech_stack or [],
        workforce_breakdown=company.workforce_breakdown or {},
        interview_experiences=[
            InterviewExperienceRead.model_validate(e) for e in company.interview_experiences
        ],
        salary_reports=[SalaryReportRead.model_validate(s) for s in company.salary_reports],
    )


@router.get("", response_model=list[CompanyDossierRead])
def list_company_dossiers(db: Session = Depends(get_db)) -> list[CompanyDossierRead]:
    """List company dossiers with tech stack, revenue model, workforce stats, rounds, and salaries."""
    stmt = select(Company).options(
        joinedload(Company.interview_experiences),
        joinedload(Company.salary_reports),
    )
    companies = list(db.scalars(stmt).unique().all())
    return [_to_dossier(c) for c in companies]


@router.get("/{company_id}", response_model=CompanyDossierRead)
def get_company_dossier(company_id: str, db: Session = Depends(get_db)) -> CompanyDossierRead:
    """Fetch a single company's deep dossier."""
    stmt = (
        select(Company)
        .where(Company.id == company_id)
        .options(
            joinedload(Company.interview_experiences),
            joinedload(Company.salary_reports),
        )
    )
    company = db.scalars(stmt).unique().first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return _to_dossier(company)
