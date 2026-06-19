import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.quiz import Quiz, QuizAttempt, QuizQuestion
from app.repositories.quiz_repository import QuizRepository
from app.schemas.quiz import QuizAttemptCreate, QuizGenerateRequest


class QuizService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.quizzes = QuizRepository(session)

    async def generate_quiz(self, payload: QuizGenerateRequest, creator_id: uuid.UUID):
        quiz = Quiz(
            course_id=payload.course_id,
            title=f"{payload.topic.title()} Adaptive Quiz",
            topic=payload.topic,
            difficulty=payload.difficulty,
            created_by=creator_id,
        )
        questions: list[QuizQuestion] = []
        for index in range(payload.mcq_count):
            questions.append(
                QuizQuestion(
                    question_type="mcq",
                    prompt=f"Which statement best explains {payload.topic} concept {index + 1}?",
                    options=[
                        f"A precise definition of {payload.topic}",
                        "An unrelated historical fact",
                        "A syntax-only detail with no concept",
                        "A distractor answer",
                    ],
                    answer=f"A precise definition of {payload.topic}",
                    explanation=f"This answer connects directly to the core idea of {payload.topic}.",
                    points=1,
                )
            )
        for index in range(payload.subjective_count):
            questions.append(
                QuizQuestion(
                    question_type="subjective",
                    prompt=f"Explain {payload.topic} in your own words and include one practical example.",
                    answer=f"A strong answer explains {payload.topic}, why it matters, and a concrete example.",
                    rubric="Award points for conceptual correctness, clarity, and relevant example.",
                    points=3,
                )
            )
        created = await self.quizzes.create_quiz(quiz, questions)
        await self.session.commit()
        return created

    async def evaluate_attempt(self, user_id: uuid.UUID, payload: QuizAttemptCreate):
        quiz = await self.quizzes.get_with_questions(payload.quiz_id)
        if not quiz:
            raise ValueError("Quiz not found")
        total_points = sum(question.points for question in quiz.questions) or 1
        earned = 0
        feedback = {}
        for question in quiz.questions:
            given = payload.answers.get(str(question.id), "").strip().lower()
            expected = question.answer.strip().lower()
            if question.question_type == "mcq":
                correct = given == expected
                earned += question.points if correct else 0
                feedback[str(question.id)] = {"correct": correct, "expected": question.answer}
            else:
                overlap = len(set(given.split()) & set(expected.split()))
                score = min(question.points, overlap / 4)
                earned += score
                feedback[str(question.id)] = {"score": score, "rubric": question.rubric}
        attempt = QuizAttempt(
            quiz_id=payload.quiz_id,
            user_id=user_id,
            answers=payload.answers,
            score=round((earned / total_points) * 100, 2),
            feedback=feedback,
        )
        created = await self.quizzes.add_attempt(attempt)
        await self.session.commit()
        return created

