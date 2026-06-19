import uuid

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import current_user, db_session, require_roles
from app.schemas.course import AssetRead, CourseCreate, CourseRead, NoteCreate, NoteRead
from app.services.course_service import CourseService
from app.utils.file_storage import save_upload

router = APIRouter(prefix="/courses", tags=["Course Management"])


@router.get("", response_model=list[CourseRead])
async def list_courses(session: AsyncSession = Depends(db_session)):
    return await CourseService(session).list_courses()


@router.post("", response_model=CourseRead)
async def create_course(
    payload: CourseCreate,
    teacher=Depends(require_roles("teacher", "admin")),
    session: AsyncSession = Depends(db_session),
):
    return await CourseService(session).create_course(payload, teacher.id)


@router.get("/{course_id}", response_model=CourseRead)
async def get_course(course_id: uuid.UUID, session: AsyncSession = Depends(db_session)):
    course = await CourseService(session).courses.get_with_lessons(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


@router.post("/{course_id}/assets", response_model=AssetRead)
async def upload_asset(
    course_id: uuid.UUID,
    asset_type: str = Form(...),
    title: str = Form(...),
    transcript: str | None = Form(None),
    file: UploadFile = File(...),
    teacher=Depends(require_roles("teacher", "admin")),
    session: AsyncSession = Depends(db_session),
):
    storage_url = await save_upload(file, str(course_id))
    return await CourseService(session).add_asset(course_id, asset_type, title, storage_url, transcript)


@router.post("/notes", response_model=NoteRead)
async def create_note(payload: NoteCreate, user=Depends(current_user), session: AsyncSession = Depends(db_session)):
    return await CourseService(session).add_note(user.id, payload)
