from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class ModelVersion:
    name: str
    version: str
    stage: str
    created_at: str


ACTIVE_MODELS = {
    "chat": ModelVersion("gpt-5", "2026-06", "production", datetime.now(timezone.utc).isoformat()),
    "embedding": ModelVersion("sentence-transformers/all-MiniLM-L6-v2", "3.3.1", "production", datetime.now(timezone.utc).isoformat()),
    "recommendation": ModelVersion("hybrid-recommender", "1.0.0", "production", datetime.now(timezone.utc).isoformat()),
}

