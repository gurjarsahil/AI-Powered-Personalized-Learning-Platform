from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import current_user, db_session
from app.schemas.quiz import QuizAttemptCreate, QuizAttemptRead, QuizGenerateRequest, QuizRead
from app.services.quiz_service import QuizService

router = APIRouter(prefix="/quizzes", tags=["Quiz Generation"])


@router.post("/generate", response_model=QuizRead)
async def generate_quiz(payload: QuizGenerateRequest, user=Depends(current_user), session: AsyncSession = Depends(db_session)):
    return await QuizService(session).generate_quiz(payload, user.id)


@router.post("/attempts", response_model=QuizAttemptRead)
async def submit_attempt(payload: QuizAttemptCreate, user=Depends(current_user), session: AsyncSession = Depends(db_session)):
    try:
        return await QuizService(session).evaluate_attempt(user.id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

