from app.ml.pipeline import MLPipeline


async def index_course_material(course_id: str) -> dict:
    return {
        "course_id": course_id,
        "status": "queued",
        "pipeline": MLPipeline().describe()["stages"],
    }


async def refresh_recommendations(user_id: str) -> dict:
    return {"user_id": user_id, "status": "queued", "algorithm": "hybrid"}

