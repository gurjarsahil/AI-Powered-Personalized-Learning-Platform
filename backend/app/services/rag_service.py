import uuid

from openai import AsyncOpenAI
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.ml.embeddings import EmbeddingProvider
from app.ml.faiss_index import IndexedChunk, VectorIndex
from app.repositories.course_repository import CourseRepository
from app.schemas.tutor import Citation, SearchResult, TutorAnswer


class RAGService:
    def __init__(self, session: AsyncSession):
        settings = get_settings()
        self.session = session
        self.settings = settings
        self.courses = CourseRepository(session)
        self.index = VectorIndex(EmbeddingProvider(settings.embedding_model))
        self.client = AsyncOpenAI(api_key=settings.openai_api_key) if settings.openai_api_key else None

    async def semantic_search(self, question: str, course_id: uuid.UUID | None = None, k: int = 5) -> list[SearchResult]:
        if course_id:
            db_chunks = await self.courses.chunks_for_course(course_id)
        else:
            db_chunks = []
        indexed = [
            IndexedChunk(
                id=str(chunk.id),
                content=chunk.content,
                source_title=chunk.source_title,
                source_url=chunk.source_url,
                page_number=chunk.page_number,
            )
            for chunk in db_chunks
        ]
        ranked = self.index.search(indexed, question, k=k)
        return [
            SearchResult(
                content=chunk.content,
                source_title=chunk.source_title,
                source_url=chunk.source_url,
                page_number=chunk.page_number,
                score=score,
            )
            for chunk, score in ranked
        ]

    async def answer(self, question: str, course_id: uuid.UUID | None = None) -> TutorAnswer:
        search_results = await self.semantic_search(question, course_id)
        context = "\n\n".join(f"[{idx + 1}] {item.source_title}: {item.content}" for idx, item in enumerate(search_results))
        if self.client and context:
            response = await self.client.chat.completions.create(
                model=self.settings.openai_model,
                messages=[
                    {"role": "system", "content": "You are a precise AI tutor. Answer using the provided course sources and cite source numbers."},
                    {"role": "user", "content": f"Question: {question}\n\nSources:\n{context}"},
                ],
            )
            answer = response.choices[0].message.content or ""
        elif context:
            answer = f"Based on the available course material: {search_results[0].content[:700]}"
        else:
            answer = "I do not have course context for that yet. Upload PDFs, videos, notes, or lesson text so I can answer with citations."
        citations = [
            Citation(source_title=item.source_title, source_url=item.source_url, page_number=item.page_number, snippet=item.content[:220])
            for item in search_results[:3]
        ]
        confidence = min(0.95, 0.55 + (0.1 * len(citations)))
        return TutorAnswer(answer=answer, citations=citations, confidence=confidence)

