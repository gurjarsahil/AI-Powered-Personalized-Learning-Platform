import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.quiz import Quiz, QuizAttempt, QuizQuestion
from app.repositories.base import Repository


class QuizRepository(Repository[Quiz]):
    model = Quiz

    def __init__(self, session: AsyncSession):
        super().__init__(session)

    async def create_quiz(self, quiz: Quiz, questions: list[QuizQuestion]) -> Quiz:
        self.session.add(quiz)
        await self.session.flush()
        for question in questions:
            question.quiz_id = quiz.id
            self.session.add(question)
        await self.session.flush()
        return await self.get_with_questions(quiz.id)

    async def get_with_questions(self, quiz_id: uuid.UUID) -> Quiz | None:
        result = await self.session.execute(select(Quiz).options(selectinload(Quiz.questions)).where(Quiz.id == quiz_id))
        return result.scalars().unique().one_or_none()

    async def add_attempt(self, attempt: QuizAttempt) -> QuizAttempt:
        self.session.add(attempt)
        await self.session.flush()
        return attempt

