import uuid

from sqlalchemy import avg, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.course import Course, Enrollment
from app.models.progress import ProgressEvent, Recommendation
from app.repositories.base import Repository


class ProgressRepository(Repository[ProgressEvent]):
    model = ProgressEvent

    def __init__(self, session: AsyncSession):
        super().__init__(session)

    async def events_for_user(self, user_id: uuid.UUID) -> list[ProgressEvent]:
        result = await self.session.execute(select(ProgressEvent).where(ProgressEvent.user_id == user_id))
        return list(result.scalars().all())

    async def topic_scores(self, user_id: uuid.UUID) -> list[tuple[str, float]]:
        result = await self.session.execute(
            select(ProgressEvent.topic, avg(ProgressEvent.score))
            .where(ProgressEvent.user_id == user_id, ProgressEvent.topic.is_not(None), ProgressEvent.score.is_not(None))
            .group_by(ProgressEvent.topic)
        )
        return [(topic, float(score or 0)) for topic, score in result.all()]

    async def teacher_course_metrics(self, teacher_id: uuid.UUID):
        result = await self.session.execute(
            select(Course.title, func.count(Enrollment.id), avg(Enrollment.progress_percent))
            .join(Enrollment, Enrollment.course_id == Course.id, isouter=True)
            .where(Course.teacher_id == teacher_id)
            .group_by(Course.title)
        )
        return result.all()


class RecommendationRepository(Repository[Recommendation]):
    model = Recommendation

