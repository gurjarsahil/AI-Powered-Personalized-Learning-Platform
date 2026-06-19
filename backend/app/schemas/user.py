import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr


class UserRead(BaseModel):
    id: uuid.UUID
    email: EmailStr
    full_name: str
    role: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class LearningProfileRead(BaseModel):
    level: str
    goals: list[str]
    interests: list[str]
    learning_style: str
    weak_topics: list[str]
    strengths: list[str]

    model_config = ConfigDict(from_attributes=True)


class LearningProfileUpdate(BaseModel):
    level: str | None = None
    goals: list[str] | None = None
    interests: list[str] | None = None
    learning_style: str | None = None

