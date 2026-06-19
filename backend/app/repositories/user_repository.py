import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import LearningProfile, User
from app.repositories.base import Repository


class UserRepository(Repository[User]):
    model = User

    def __init__(self, session: AsyncSession):
        super().__init__(session)

    async def by_email(self, email: str) -> User | None:
        result = await self.session.execute(select(User).where(User.email == email.lower()))
        return result.scalar_one_or_none()

    async def profile_for_user(self, user_id: uuid.UUID) -> LearningProfile | None:
        result = await self.session.execute(select(LearningProfile).where(LearningProfile.user_id == user_id))
        return result.scalar_one_or_none()

