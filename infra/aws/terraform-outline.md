# Terraform Module Outline

Recommended modules:

- `network`: VPC, public subnets, private subnets, NAT gateways, route tables
- `security`: ALB, ECS, RDS, and VPC endpoint security groups
- `database`: RDS PostgreSQL, subnet group, parameter group, backup policy
- `storage`: S3 course assets, lifecycle rules, KMS encryption
- `compute`: ECS cluster, task definitions, services, autoscaling policies
- `edge`: CloudFront, ACM certificate, WAF
- `observability`: CloudWatch log groups, alarms, dashboard
- `secrets`: Secrets Manager entries and IAM access policies

Keep state in an encrypted S3 backend with DynamoDB locking.

