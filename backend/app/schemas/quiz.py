import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class QuizGenerateRequest(BaseModel):
    course_id: uuid.UUID
    topic: str
    difficulty: str = "medium"
    mcq_count: int = 5
    subjective_count: int = 2


class QuizQuestionRead(BaseModel):
    id: uuid.UUID | None = None
    question_type: str
    prompt: str
    options: list[str] = []
    answer: str
    rubric: str | None = None
    explanation: str | None = None
    points: int = 1

    model_config = ConfigDict(from_attributes=True)


class QuizRead(BaseModel):
    id: uuid.UUID
    course_id: uuid.UUID
    title: str
    topic: str
    difficulty: str
    created_at: datetime
    questions: list[QuizQuestionRead]

    model_config = ConfigDict(from_attributes=True)


class QuizAttemptCreate(BaseModel):
    quiz_id: uuid.UUID
    answers: dict[str, str]


class QuizAttemptRead(BaseModel):
    id: uuid.UUID
    score: float
    feedback: dict

    model_config = ConfigDict(from_attributes=True)

