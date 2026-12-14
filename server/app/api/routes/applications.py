from collections import Counter

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.domain import Application
from app.schemas.tracker import (
    ApplicationCreate,
    ApplicationRead,
    ApplicationUpdate,
    TrackerAnalyticsResponse,
)

router = APIRouter(prefix="/applications", tags=["Application Tracker"])

INTERVIEW_STAGES = {"OA / Screening", "Interview", "Offer"}


@router.get("", response_model=list[ApplicationRead])
def list_applications(
    portal: str | None = Query(None),
    company: str | None = Query(None),
    role_family: str | None = Query(None),
    stage: str | None = Query(None),
    channel: str | None = Query(None),
    db: Session = Depends(get_db),
) -> list[Application]:
    """List applications with multi-dimensional filtering (portal, company, role, stage, channel)."""
    stmt = select(Application).order_by(Application.created_at.desc())
    if portal:
        stmt = stmt.where(Application.portal.ilike(f"%{portal}%"))
    if company:
        stmt = stmt.where(Application.company_name.ilike(f"%{company}%"))
    if role_family:
        stmt = stmt.where(Application.role_family.ilike(f"%{role_family}%"))
    if stage:
        stmt = stmt.where(Application.stage == stage)
    if channel:
        stmt = stmt.where(Application.channel == channel)
    return list(db.scalars(stmt).all())


@router.post("", response_model=ApplicationRead, status_code=201)
def create_application(
    payload: ApplicationCreate, db: Session = Depends(get_db)
) -> Application:
    """Create a new tracked application."""
    app_row = Application(**payload.model_dump())
    db.add(app_row)
    db.commit()
    db.refresh(app_row)
    return app_row


@router.patch("/{application_id}", response_model=ApplicationRead)
def update_application(
    application_id: str, payload: ApplicationUpdate, db: Session = Depends(get_db)
) -> Application:
    """Update stage, channel, notes, or truth verdict for an application."""
    app_row = db.get(Application, application_id)
    if not app_row:
        raise HTTPException(status_code=404, detail="Application not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(app_row, field, value)
    db.commit()
    db.refresh(app_row)
    return app_row


@router.get("/analytics", response_model=TrackerAnalyticsResponse)
def application_analytics(db: Session = Depends(get_db)) -> TrackerAnalyticsResponse:
    """Compute stage, portal, and channel conversion analytics."""
    rows = list(db.scalars(select(Application)).all())
    by_stage = dict(Counter(r.stage for r in rows))
    by_portal = dict(Counter(r.portal for r in rows))
    by_channel = dict(Counter(r.channel for r in rows))

    ref_apps = [r for r in rows if r.channel.lower() == "referral"]
    cold_apps = [r for r in rows if r.channel.lower() == "cold apply"]

    ref_conv = (
        round(sum(1 for r in ref_apps if r.stage in INTERVIEW_STAGES) / len(ref_apps) * 100, 1)
        if ref_apps
        else 0.0
    )
    cold_conv = (
        round(sum(1 for r in cold_apps if r.stage in INTERVIEW_STAGES) / len(cold_apps) * 100, 1)
        if cold_apps
        else 0.0
    )

    return TrackerAnalyticsResponse(
        total_applications=len(rows),
        by_stage=by_stage,
        by_portal=by_portal,
        by_channel=by_channel,
        referral_conversion_rate=ref_conv,
        cold_conversion_rate=cold_conv,
    )
