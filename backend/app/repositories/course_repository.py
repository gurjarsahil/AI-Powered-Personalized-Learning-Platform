import re
import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.course import Course, CourseAsset, Lesson, Note
from app.models.progress import DocumentChunk
from app.repositories.base import Repository


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "course"


class CourseRepository(Repository[Course]):
    model = Course

    def __init__(self, session: AsyncSession):
        super().__init__(session)

    async def list_published(self) -> list[Course]:
        result = await self.session.execute(
            select(Course).options(selectinload(Course.lessons)).where(Course.published.is_(True)).order_by(Course.created_at.desc())
        )
        return list(result.scalars().unique().all())

    async def get_with_lessons(self, course_id: uuid.UUID) -> Course | None:
        result = await self.session.execute(
            select(Course).options(selectinload(Course.lessons), selectinload(Course.assets)).where(Course.id == course_id)
        )
        return result.scalars().unique().one_or_none()

    async def create_course(self, course: Course, lessons: list[Lesson]) -> Course:
        self.session.add(course)
        await self.session.flush()
        for lesson in lessons:
            lesson.course_id = course.id
            self.session.add(lesson)
        await self.session.flush()
        return course

    async def add_asset(self, asset: CourseAsset) -> CourseAsset:
        self.session.add(asset)
        await self.session.flush()
        return asset

    async def add_note(self, note: Note) -> Note:
        self.session.add(note)
        await self.session.flush()
        return note

    async def chunks_for_course(self, course_id: uuid.UUID) -> list[DocumentChunk]:
        result = await self.session.execute(select(DocumentChunk).where(DocumentChunk.course_id == course_id))
        return list(result.scalars().all())

