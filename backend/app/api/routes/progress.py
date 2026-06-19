from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import current_user, db_session
from app.schemas.progress import AnalyticsSummary, ProgressEventCreate, ProgressEventRead
from app.schemas.user import LearningProfileRead, LearningProfileUpdate
from app.services.analytics_service import AnalyticsService
from app.services.learning_profile_service import LearningProfileService

router = APIRouter(prefix="/progress", tags=["Progress Tracking"])


@router.post("/events", response_model=ProgressEventRead)
async def record_event(payload: ProgressEventCreate, user=Depends(current_user), session: AsyncSession = Depends(db_session)):
    return await AnalyticsService(session).record_event(user.id, payload)


@router.get("/analytics", response_model=AnalyticsSummary)
async def analytics(user=Depends(current_user), session: AsyncSession = Depends(db_session)):
    return await AnalyticsService(session).summary(user.id)


@router.get("/profile", response_model=LearningProfileRead)
async def get_profile(user=Depends(current_user), session: AsyncSession = Depends(db_session)):
    return await LearningProfileService(session).get_or_create(user.id)


@router.patch("/profile", response_model=LearningProfileRead)
async def update_profile(payload: LearningProfileUpdate, user=Depends(current_user), session: AsyncSession = Depends(db_session)):
    return await LearningProfileService(session).update_profile(user.id, payload)

