from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import current_user, db_session, require_roles
from app.schemas.dashboard import StudentDashboard, TeacherCourseMetric, TeacherDashboard
from app.services.analytics_service import AnalyticsService
from app.services.recommendation_service import RecommendationService

router = APIRouter(prefix="/dashboards", tags=["Dashboards"])


@router.get("/student", response_model=StudentDashboard)
async def student_dashboard(user=Depends(require_roles("student", "admin")), session: AsyncSession = Depends(db_session)):
    analytics = await AnalyticsService(session).summary(user.id)
    recommendations = await RecommendationService(session).recommend_courses(user.id, limit=4)
    return StudentDashboard(
        analytics=analytics,
        recommended_courses=recommendations,
        recommended_quizzes=["Adaptive review", "Weak topic sprint", "Course readiness check"],
        mentor_message="Focus on one weak topic, complete a short quiz, then ask the AI tutor to explain missed ideas with sources.",
    )


@router.get("/teacher", response_model=TeacherDashboard)
async def teacher_dashboard(teacher=Depends(require_roles("teacher", "admin")), session: AsyncSession = Depends(db_session)):
    rows = await AnalyticsService(session).teacher_dashboard_metrics(teacher.id)
    metrics = [
        TeacherCourseMetric(
            course_title=row[0],
            enrolled_students=int(row[1] or 0),
            average_progress=float(row[2] or 0),
            weak_topics=[],
        )
        for row in rows
    ]
    return TeacherDashboard(
        total_students=sum(metric.enrolled_students for metric in metrics),
        course_metrics=metrics,
        interventions=["Review students below 40% progress", "Generate remedial quizzes for weak topics"],
    )

