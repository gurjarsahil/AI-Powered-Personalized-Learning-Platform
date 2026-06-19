from dataclasses import dataclass

import numpy as np

from app.ml.embeddings import EmbeddingProvider


@dataclass
class IndexedChunk:
    id: str
    content: str
    source_title: str
    source_url: str | None
    page_number: int | None


class VectorIndex:
    def __init__(self, embedding_provider: EmbeddingProvider):
        self.embedding_provider = embedding_provider

    def search(self, chunks: list[IndexedChunk], query: str, k: int = 5) -> list[tuple[IndexedChunk, float]]:
        if not chunks:
            return []
        query_vector = self.embedding_provider.embed([query])[0]
        chunk_vectors = self.embedding_provider.embed([chunk.content for chunk in chunks])
        scores = np.dot(chunk_vectors, query_vector)
        ranked_indexes = np.argsort(scores)[::-1][:k]
        return [(chunks[index], float(scores[index])) for index in ranked_indexes]

