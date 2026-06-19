from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import current_user, db_session
from app.schemas.tutor import SearchResult, TutorAnswer, TutorQuestion
from app.services.rag_service import RAGService

router = APIRouter(prefix="/tutor", tags=["AI Tutor"])


@router.post("/ask", response_model=TutorAnswer)
async def ask_tutor(payload: TutorQuestion, user=Depends(current_user), session: AsyncSession = Depends(db_session)):
    return await RAGService(session).answer(payload.question, payload.course_id)


@router.post("/search", response_model=list[SearchResult])
async def semantic_search(payload: TutorQuestion, user=Depends(current_user), session: AsyncSession = Depends(db_session)):
    return await RAGService(session).semantic_search(payload.question, payload.course_id)

