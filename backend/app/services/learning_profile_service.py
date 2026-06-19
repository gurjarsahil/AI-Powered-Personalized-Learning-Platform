import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import LearningProfile
from app.repositories.progress_repository import ProgressRepository
from app.repositories.user_repository import UserRepository
from app.schemas.user import LearningProfileUpdate


class LearningProfileService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.users = UserRepository(session)
        self.progress = ProgressRepository(session)

    async def get_or_create(self, user_id: uuid.UUID) -> LearningProfile:
        profile = await self.users.profile_for_user(user_id)
        if profile:
            return profile
        profile = LearningProfile(user_id=user_id)
        self.session.add(profile)
        await self.session.commit()
        return profile

    async def update_profile(self, user_id: uuid.UUID, payload: LearningProfileUpdate) -> LearningProfile:
        profile = await self.get_or_create(user_id)
        for field, value in payload.model_dump(exclude_unset=True).items():
            setattr(profile, field, value)
        profile.learning_style = await self.detect_learning_style(user_id, profile.learning_style)
        await self.session.commit()
        return profile

    async def detect_learning_style(self, user_id: uuid.UUID, fallback: str = "balanced") -> str:
        events = await self.progress.events_for_user(user_id)
        video_time = sum(event.duration_seconds for event in events if event.event_type == "video_watch")
        reading_time = sum(event.duration_seconds for event in events if event.event_type == "lesson_read")
        quiz_events = len([event for event in events if event.event_type == "quiz_attempt"])
        if video_time > reading_time * 1.4:
            return "visual"
        if reading_time > video_time * 1.4:
            return "reading"
        if quiz_events >= 5:
            return "practice_first"
        return fallback

