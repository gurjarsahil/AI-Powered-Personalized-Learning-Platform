from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import current_user, db_session
from app.schemas.progress import RecommendationRead
from app.services.recommendation_service import RecommendationService

router = APIRouter(prefix="/recommendations", tags=["Recommendation System"])


@router.get("/courses", response_model=list[RecommendationRead])
async def course_recommendations(user=Depends(current_user), session: AsyncSession = Depends(db_session)):
    return await RecommendationService(session).recommend_courses(user.id)

