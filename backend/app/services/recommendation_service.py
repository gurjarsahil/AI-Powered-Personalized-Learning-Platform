import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.course import Course
from app.repositories.progress_repository import ProgressRepository
from app.repositories.user_repository import UserRepository
from app.schemas.progress import RecommendationRead


class RecommendationService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.users = UserRepository(session)
        self.progress = ProgressRepository(session)

    async def recommend_courses(self, user_id: uuid.UUID, limit: int = 6) -> list[RecommendationRead]:
        profile = await self.users.profile_for_user(user_id)
        topic_scores = await self.progress.topic_scores(user_id)
        weak_topics = {topic for topic, score in topic_scores if score < 70}
        interests = set(profile.interests if profile else [])
        result = await self.session.execute(select(Course).where(Course.published.is_(True)))
        courses = list(result.scalars().all())
        ranked = []
        for course in courses:
            content_score = 0.35
            if course.subject in interests:
                content_score += 0.35
            if course.subject in weak_topics:
                content_score += 0.2
            collaborative_score = 0.15
            difficulty_score = 0.1 if (profile and course.difficulty == profile.level) else 0.05
            score = min(1.0, content_score + collaborative_score + difficulty_score)
            reason = self._reason(course, interests, weak_topics)
            ranked.append((score, course, reason))
        ranked.sort(key=lambda item: item[0], reverse=True)
        return [
            RecommendationRead(
                course_id=course.id,
                title=course.title,
                subject=course.subject,
                difficulty=course.difficulty,
                score=round(score, 3),
                reason=reason,
                algorithm="hybrid",
            )
            for score, course, reason in ranked[:limit]
        ]

    def _reason(self, course: Course, interests: set[str], weak_topics: set[str]) -> str:
        if course.subject in weak_topics:
            return f"Recommended to strengthen your weak topic: {course.subject}."
        if course.subject in interests:
            return f"Recommended because it matches your interest in {course.subject}."
        return "Recommended based on learner activity patterns and course relevance."

