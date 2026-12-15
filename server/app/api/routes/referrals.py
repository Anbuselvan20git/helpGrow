from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.domain import Connection, ReferralOutreach
from app.schemas.referrals import (
    ConnectionCreate,
    ConnectionRead,
    ReferralAnalyticsResponse,
    ReferralOutreachCreate,
    ReferralOutreachRead,
)

router = APIRouter(prefix="/referrals", tags=["Connections & Referrals"])


@router.get("/connections", response_model=list[ConnectionRead])
def list_connections(db: Session = Depends(get_db)) -> list[Connection]:
    """List LinkedIn & network contacts available for referral requests."""
    return list(db.scalars(select(Connection).order_by(Connection.created_at.desc())).all())


@router.post("/connections", response_model=ConnectionRead, status_code=201)
def create_connection(
    payload: ConnectionCreate, db: Session = Depends(get_db)
) -> Connection:
    """Add a new LinkedIn connection to the referral CRM."""
    conn = Connection(**payload.model_dump())
    db.add(conn)
    db.commit()
    db.refresh(conn)
    return conn


@router.get("/outreach", response_model=list[ReferralOutreachRead])
def list_outreach(db: Session = Depends(get_db)) -> list[ReferralOutreach]:
    """List referral outreach logs."""
    return list(
        db.scalars(select(ReferralOutreach).order_by(ReferralOutreach.created_at.desc())).all()
    )


@router.post("/outreach", response_model=ReferralOutreachRead, status_code=201)
def create_outreach(
    payload: ReferralOutreachCreate, db: Session = Depends(get_db)
) -> ReferralOutreach:
    """Log a referral request to a saved connection."""
    conn = db.get(Connection, payload.connection_id)
    if not conn:
        raise HTTPException(status_code=404, detail="Connection not found")
    outreach = ReferralOutreach(**payload.model_dump())
    db.add(outreach)
    db.commit()
    db.refresh(outreach)
    return outreach


@router.get("/analytics", response_model=ReferralAnalyticsResponse)
def referral_analytics(db: Session = Depends(get_db)) -> ReferralAnalyticsResponse:
    """Compute reply rate and referral conversion metrics."""
    rows = list(db.scalars(select(ReferralOutreach)).all())
    total = len(rows)
    replied = sum(1 for r in rows if r.replied)
    referred = sum(1 for r in rows if r.referred)
    return ReferralAnalyticsResponse(
        total_outreach=total,
        total_replied=replied,
        total_referred=referred,
        reply_rate_pct=round((replied / total) * 100, 1) if total else 0.0,
        referral_rate_pct=round((referred / total) * 100, 1) if total else 0.0,
    )
