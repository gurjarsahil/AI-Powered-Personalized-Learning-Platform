from enum import StrEnum


class UserRole(StrEnum):
    student = "student"
    teacher = "teacher"
    admin = "admin"


class AssetType(StrEnum):
    pdf = "pdf"
    video = "video"
    note = "note"


class QuestionType(StrEnum):
    mcq = "mcq"
    subjective = "subjective"

