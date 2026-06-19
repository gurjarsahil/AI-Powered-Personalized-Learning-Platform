from app.ml.versioning import ACTIVE_MODELS


class MLPipeline:
    def describe(self) -> dict:
        return {
            "stages": [
                "ingest course PDFs/videos/notes",
                "extract text and transcripts",
                "chunk documents",
                "create embeddings",
                "index chunks in FAISS",
                "score recommendations",
                "monitor answer quality and drift",
            ],
            "active_models": {key: value.__dict__ for key, value in ACTIVE_MODELS.items()},
        }

