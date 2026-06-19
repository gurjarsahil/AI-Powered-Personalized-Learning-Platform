import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.progress import ProgressEvent
from app.repositories.progress_repository import ProgressRepository
from app.schemas.progress import AnalyticsSummary, ProgressEventCreate


class AnalyticsService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.progress = ProgressRepository(session)

    async def record_event(self, user_id: uuid.UUID, payload: ProgressEventCreate) -> ProgressEvent:
        event = ProgressEvent(user_id=user_id, **payload.model_dump())
        self.session.add(event)
        await self.session.commit()
        return event

    async def summary(self, user_id: uuid.UUID) -> AnalyticsSummary:
        events = await self.progress.events_for_user(user_id)
        completed_lessons = len([event for event in events if event.event_type == "lesson_complete"])
        scores = [float(event.score) for event in events if event.score is not None]
        average_score = round(sum(scores) / len(scores), 2) if scores else 0.0
        topic_scores = await self.progress.topic_scores(user_id)
        weak_topics = [topic for topic, score in topic_scores if score < 70][:5]
        total_learning_minutes = sum(event.duration_seconds for event in events) // 60
        predicted = min(0.98, 0.35 + completed_lessons * 0.05 + average_score / 220)
        return AnalyticsSummary(
            completed_lessons=completed_lessons,
            average_score=average_score,
            weak_topics=weak_topics,
            predicted_completion_probability=round(predicted, 2),
            total_learning_minutes=total_learning_minutes,
        )

    async def teacher_dashboard_metrics(self, teacher_id: uuid.UUID):
        rows = await self.progress.teacher_course_metrics(teacher_id)
        return rows

