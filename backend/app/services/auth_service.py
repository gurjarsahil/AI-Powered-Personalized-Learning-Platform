from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import create_access_token, hash_password, verify_password
from app.models.enums import UserRole
from app.models.user import LearningProfile, User
from app.repositories.user_repository import UserRepository


class AuthService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.users = UserRepository(session)

    async def register(self, email: str, password: str, full_name: str, role: str) -> tuple[User, str]:
        if role not in {item.value for item in UserRole}:
            raise HTTPException(status_code=400, detail="Invalid role")
        existing = await self.users.by_email(email)
        if existing:
            raise HTTPException(status_code=409, detail="Email already registered")
        user = User(email=email.lower(), full_name=full_name, hashed_password=hash_password(password), role=UserRole(role))
        self.session.add(user)
        await self.session.flush()
        if role == UserRole.student:
            self.session.add(LearningProfile(user_id=user.id))
        await self.session.commit()
        token = create_access_token(str(user.id), {"role": user.role.value})
        return user, token

    async def login(self, email: str, password: str) -> tuple[User, str]:
        user = await self.users.by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
        if not user.is_active:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User is disabled")
        token = create_access_token(str(user.id), {"role": user.role.value})
        return user, token

