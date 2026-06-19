import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class LessonCreate(BaseModel):
    title: str
    content: str
    topic_tags: list[str] = []
    position: int = 0


class LessonRead(LessonCreate):
    id: uuid.UUID
    course_id: uuid.UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CourseCreate(BaseModel):
    title: str
    description: str
    subject: str
    difficulty: str = "beginner"
    thumbnail_url: str | None = None
    published: bool = False
    lessons: list[LessonCreate] = []


class CourseRead(BaseModel):
    id: uuid.UUID
    title: str
    slug: str
    description: str
    subject: str
    difficulty: str
    thumbnail_url: str | None
    published: bool
    created_at: datetime
    lessons: list[LessonRead] = []

    model_config = ConfigDict(from_attributes=True)


class AssetRead(BaseModel):
    id: uuid.UUID
    course_id: uuid.UUID
    asset_type: str
    title: str
    storage_url: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class NoteCreate(BaseModel):
    course_id: uuid.UUID
    lesson_id: uuid.UUID | None = None
    body: str


class NoteRead(NoteCreate):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

