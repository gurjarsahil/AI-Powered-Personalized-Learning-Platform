from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest
from starlette.responses import Response
from fastapi import APIRouter

from app.ml.pipeline import MLPipeline

router = APIRouter(tags=["Operations"])
REQUESTS = Counter("learning_platform_health_checks_total", "Health checks served")


@router.get("/health")
async def health():
    REQUESTS.inc()
    return {"status": "ok"}


@router.get("/ml/pipeline")
async def ml_pipeline():
    return MLPipeline().describe()


@router.get("/metrics")
async def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

