# merchant-api

REST API that lets merchants manage products and orders and read order history. Runs on ECS Fargate behind an ALB with WAF, backed by RDS PostgreSQL and Redis.

- **Owner:** Application Engineering (head of applications)
- **Tier:** 1 (customer-facing)
- **Runtime:** AWS us-east-1

## Layout
| Path | What lives here |
|---|---|
| `src/merchant_api/` | FastAPI service (routes, auth, orders) |
| `openapi.yaml` | Public API contract |
| `infra/terraform/` | ALB, WAF, ECS, RDS, security groups |
| `docs/architecture/` | Architecture artifacts (source of truth for Lucid) |
| `docs/adr/` | Architecture decision records |
| `lucid-map.yml` | Maps each architecture doc to its governed Lucid artifact |

## Architecture docs and Lucid
The markdown in `docs/architecture/` is the source of truth. Governed diagrams in Lucid are updated one way: GitHub change, Lucid draft, owner review and approval, publish. See `CLAUDE.md`.
