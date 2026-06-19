import uuid

from pydantic import BaseModel


class TutorQuestion(BaseModel):
    course_id: uuid.UUID | None = None
    question: str


class Citation(BaseModel):
    source_title: str
    source_url: str | None = None
    page_number: int | None = None
    snippet: str


class TutorAnswer(BaseModel):
    answer: str
    citations: list[Citation]
    confidence: float


class SearchResult(BaseModel):
    content: str
    source_title: str
    score: float
    source_url: str | None = None
    page_number: int | None = None

