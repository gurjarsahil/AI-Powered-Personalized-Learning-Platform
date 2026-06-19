import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ProgressEventCreate(BaseModel):
    course_id: uuid.UUID | None = None
    lesson_id: uuid.UUID | None = None
    event_type: str
    score: float | None = None
    duration_seconds: int = 0
    topic: str | None = None


class ProgressEventRead(ProgressEventCreate):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AnalyticsSummary(BaseModel):
    completed_lessons: int
    average_score: float
    weak_topics: list[str]
    predicted_completion_probability: float
    total_learning_minutes: int


class RecommendationRead(BaseModel):
    course_id: uuid.UUID
    title: str
    subject: str
    difficulty: str
    score: float
    reason: str
    algorithm: str

