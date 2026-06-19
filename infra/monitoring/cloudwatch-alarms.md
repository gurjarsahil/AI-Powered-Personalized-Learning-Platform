# Monitoring Checklist

Track these production signals:

- API request latency p50, p95, p99
- API 4xx and 5xx rates
- Tutor answer latency and retrieval hit count
- Quiz generation latency
- Recommendation generation latency
- RDS CPU, storage, connections, deadlocks
- ECS CPU and memory utilization
- OpenAI provider errors and token usage
- Upload failures
- Background indexing failures

Recommended alarms:

- Backend 5xx rate greater than 2% for 5 minutes
- API p95 latency greater than 2 seconds for 10 minutes
- RDS storage below 20%
- ECS memory greater than 80% for 10 minutes
- AI provider error rate greater than 5% for 5 minutes

