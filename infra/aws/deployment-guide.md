# AWS Deployment Guide

## Target Architecture

- Frontend: S3 + CloudFront, or ECS Fargate if server rendering is required
- Backend: ECS Fargate service behind an Application Load Balancer
- Database: Amazon RDS PostgreSQL
- Course assets: S3 bucket with private objects and signed URLs
- Vector data: EFS volume for FAISS, or OpenSearch Serverless vector engine for larger scale
- Secrets: AWS Secrets Manager
- Logs: CloudWatch Logs
- Metrics and alarms: CloudWatch + Prometheus endpoint scraping
- CI/CD: GitHub Actions building and pushing images to ECR, then updating ECS services

## Deployment Steps

1. Create ECR repositories:

```bash
aws ecr create-repository --repository-name ai-learning-backend
aws ecr create-repository --repository-name ai-learning-frontend
```

2. Create RDS PostgreSQL:

- Engine: PostgreSQL 16
- Storage: gp3
- Multi-AZ: enabled for production
- Public access: disabled
- Security group: allow inbound 5432 from ECS service security group only

3. Create S3 buckets:

- `ai-learning-course-assets`
- `ai-learning-frontend-static` if deploying static assets separately

4. Store secrets:

```bash
aws secretsmanager create-secret --name ai-learning/prod \
  --secret-string '{"DATABASE_URL":"postgresql+asyncpg://...","SECRET_KEY":"...","OPENAI_API_KEY":"...","OPENAI_MODEL":"gpt-5"}'
```

5. Create ECS cluster and services:

- Backend task: Python image, port 8000
- Frontend task: Next image, port 3000
- Attach backend to ALB path `/api/*`
- Attach frontend to ALB root path, or deploy via CloudFront

6. Run database schema:

```bash
psql "$DATABASE_URL_SYNC" -f database/schema.sql
```

7. Configure autoscaling:

- Backend CPU target: 60%
- Frontend CPU target: 50%
- Minimum tasks: 2
- Maximum tasks: based on expected traffic

## Production Hardening

- Move uploads to S3 instead of container local storage.
- Replace local FAISS file persistence with EFS or managed vector search.
- Rotate `SECRET_KEY` and OpenAI keys through Secrets Manager.
- Add WAF to CloudFront/ALB.
- Add RDS automated backups and point-in-time recovery.
- Configure CloudWatch alarms for API 5xx, latency, CPU, memory, and RDS connections.
- Use private subnets for ECS tasks and RDS.

