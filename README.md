# AI-Powered Personalized Learning Platform

A full-scale Coursera-style learning platform with a ChatGPT-style AI tutor. The project includes a Next.js frontend, FastAPI backend, PostgreSQL schema, RAG pipeline, recommendation engine, Docker setup, and AWS deployment notes.

## Stack

- Frontend: Next.js, TypeScript, Tailwind CSS, shadcn-style UI primitives
- Backend: FastAPI, async SQLAlchemy, Repository Pattern, Clean Architecture boundaries
- Database: PostgreSQL
- AI: OpenAI GPT-5-compatible chat interface, LangChain-ready orchestration, FAISS, Sentence Transformers
- Infrastructure: Docker Compose locally, AWS ECS/RDS/S3/CloudFront deployment guide

## Quick Start

1. Copy `.env.example` to `.env`.
2. Add your OpenAI API key.
3. Run:

```bash
docker compose up --build
```

Services:

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API docs: http://localhost:8000/docs
- PostgreSQL: localhost:5432

Seeded users are created automatically on first backend startup:

- Student: `student@example.com` / `Password123!`
- Teacher: `teacher@example.com` / `Password123!`
- Admin: `admin@example.com` / `Password123!`

## What Is Included

- Role-based authentication for students, teachers, and admins
- Course creation, lessons, notes, PDF/video upload metadata
- AI tutor with RAG, semantic search, context-aware answers, citations
- Quiz generation with MCQ and subjective question support
- Auto-evaluation service scaffold
- Learning profile and style detection
- Progress analytics, weak-topic detection, performance prediction
- Collaborative, content-based, and hybrid recommendations
- Teacher and student dashboards
- Dockerized local stack
- AWS deployment guide
- CI/CD workflow template
- Logging and health/metrics endpoints

## Repository Layout

```text
ai-learning-platform/
  backend/
    app/
      api/
      core/
      db/
      ml/
      models/
      repositories/
      schemas/
      services/
      utils/
    requirements.txt
    Dockerfile
  frontend/
    app/
    components/
    lib/
    package.json
    Dockerfile
  database/
    schema.sql
  infra/
    aws/
    monitoring/
  .github/
    workflows/
  docker-compose.yml
```

## Architecture

The backend is organized around clean boundaries:

- API routes only parse requests and return responses.
- Services implement business logic.
- Repositories own persistence.
- ML modules own embeddings, vector search, RAG, and model metadata.
- Models and schemas stay separate to avoid leaking database shape into API contracts.

This makes the codebase ready to split into independent services:

- `auth-service`
- `course-service`
- `tutor-service`
- `quiz-service`
- `analytics-service`
- `recommendation-service`

## Production Notes

Use object storage for course assets in production. The local implementation stores upload metadata and can persist uploaded files to a container volume for development.

The AI implementation uses a provider abstraction. Configure `OPENAI_API_KEY` and `OPENAI_MODEL=gpt-5` in production, or use the deterministic fallback behavior for local UI testing.
