from fastapi import APIRouter

from app.api.routes import applications, health, intelligence, jobs, referrals, truth

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(truth.router)
api_router.include_router(applications.router)
api_router.include_router(referrals.router)
api_router.include_router(jobs.router)
api_router.include_router(intelligence.router)
