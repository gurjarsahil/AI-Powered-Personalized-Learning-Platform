from pydantic import BaseModel

from app.schemas.progress import AnalyticsSummary, RecommendationRead


class StudentDashboard(BaseModel):
    analytics: AnalyticsSummary
    recommended_courses: list[RecommendationRead]
    recommended_quizzes: list[str]
    mentor_message: str


class TeacherCourseMetric(BaseModel):
    course_title: str
    enrolled_students: int
    average_progress: float
    weak_topics: list[str]


class TeacherDashboard(BaseModel):
    total_students: int
    course_metrics: list[TeacherCourseMetric]
    interventions: list[str]

