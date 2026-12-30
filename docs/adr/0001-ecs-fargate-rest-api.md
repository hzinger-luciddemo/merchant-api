# ADR 0001: REST API on ECS Fargate behind ALB and WAF

Status: Accepted

## Context
Merchants need a stable, authenticated REST API with predictable latency. The team wants minimal operational overhead.

## Decision
Run the API as a FastAPI service on ECS Fargate in private subnets. Expose it only through an ALB with WAF. Use RDS PostgreSQL as the system of record and Redis for caching. Outbound calls to third parties go through a NAT gateway with an allow-list.

## Consequences
- A single public entry point to defend.
- Every new outbound dependency needs an allow-list entry and a row in the ingress/egress artifact.
