import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.course import Course, CourseAsset, Lesson, Note
from app.repositories.course_repository import CourseRepository, slugify
from app.schemas.course import CourseCreate, NoteCreate


class CourseService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.courses = CourseRepository(session)

    async def list_courses(self):
        return await self.courses.list_published()

    async def create_course(self, payload: CourseCreate, teacher_id: uuid.UUID):
        course = Course(
            title=payload.title,
            slug=f"{slugify(payload.title)}-{uuid.uuid4().hex[:6]}",
            description=payload.description,
            subject=payload.subject,
            difficulty=payload.difficulty,
            teacher_id=teacher_id,
            thumbnail_url=payload.thumbnail_url,
            published=payload.published,
        )
        lessons = [Lesson(**lesson.model_dump()) for lesson in payload.lessons]
        created = await self.courses.create_course(course, lessons)
        await self.session.commit()
        return await self.courses.get_with_lessons(created.id)

    async def add_asset(self, course_id: uuid.UUID, asset_type: str, title: str, storage_url: str, transcript: str | None = None):
        asset = CourseAsset(course_id=course_id, asset_type=asset_type, title=title, storage_url=storage_url, transcript=transcript)
        created = await self.courses.add_asset(asset)
        await self.session.commit()
        return created

    async def add_note(self, user_id: uuid.UUID, payload: NoteCreate):
        note = Note(user_id=user_id, **payload.model_dump())
        created = await self.courses.add_note(note)
        await self.session.commit()
        return created

