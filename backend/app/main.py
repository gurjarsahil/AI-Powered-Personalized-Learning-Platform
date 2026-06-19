from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select

from app.api.routes import auth, courses, dashboards, health, progress, quizzes, recommendations, tutor
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.core.security import hash_password
from app.db.session import AsyncSessionLocal, engine
from app.models import Base
from app.models.course import Course, Lesson
from app.models.progress import DocumentChunk
from app.models.user import LearningProfile, User


async def seed_data() -> None:
    async with AsyncSessionLocal() as session:
        existing = await session.execute(select(User).where(User.email == "student@example.com"))
        if existing.scalar_one_or_none():
            return
        student = User(email="student@example.com", full_name="Student Demo", hashed_password=hash_password("Password123!"), role="student")
        teacher = User(email="teacher@example.com", full_name="Teacher Demo", hashed_password=hash_password("Password123!"), role="teacher")
        admin = User(email="admin@example.com", full_name="Admin Demo", hashed_password=hash_password("Password123!"), role="admin")
        session.add_all([student, teacher, admin])
        await session.flush()
        session.add(LearningProfile(user_id=student.id, level="beginner", interests=["AI", "Python"], goals=["Build AI apps"]))
        course = Course(
            title="Applied AI with Python",
            slug="applied-ai-python-demo",
            description="Build practical AI applications with embeddings, retrieval, evaluation, and deployment.",
            subject="AI",
            difficulty="beginner",
            teacher_id=teacher.id,
            published=True,
            thumbnail_url="https://images.unsplash.com/photo-1677442136019-21780ecad995",
        )
        session.add(course)
        await session.flush()
        lesson = Lesson(
            course_id=course.id,
            title="Retrieval Augmented Generation",
            content="RAG combines semantic search over trusted course content with a language model answer.",
            topic_tags=["RAG", "Embeddings", "Semantic Search"],
            position=1,
        )
        session.add(lesson)
        session.add(
            DocumentChunk(
                course_id=course.id,
                content="Retrieval Augmented Generation first retrieves relevant chunks from course PDFs, transcripts, and notes, then asks a model to answer using that context. Citations should point back to the source chunk.",
                source_title="RAG Fundamentals Note",
                source_url="course://applied-ai-python-demo/rag",
                page_number=1,
                chunk_index=0,
            )
        )
        await session.commit()


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    configure_logging(settings.log_level)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await seed_data()
    yield


settings = get_settings()
app = FastAPI(title=settings.project_name, version="1.0.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(auth.router, prefix="/api/v1")
app.include_router(courses.router, prefix="/api/v1")
app.include_router(tutor.router, prefix="/api/v1")
app.include_router(quizzes.router, prefix="/api/v1")
app.include_router(progress.router, prefix="/api/v1")
app.include_router(recommendations.router, prefix="/api/v1")
app.include_router(dashboards.router, prefix="/api/v1")

