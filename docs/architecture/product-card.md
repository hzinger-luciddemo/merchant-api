# Product Card: Merchant API

| Field | Value |
|---|---|
| Name | Merchant API |
| Type | API application |
| Owner | Head of Applications |
| Engineering contact | #merchant-api |
| Tier | 1 |
| Environments | staging, prod (AWS us-east-1) |
| Data classification | Confidential (orders, merchant data); payment data handled by provider, never stored |
| Consumers | Merchants (REST clients), Support Staff (admin console), Partners (webhooks) |
| SLO | 99.9% availability, p95 latency under 300 ms; webhooks delivered within 60 s, 99% |
| Runbook | docs/runbook.md (not yet written) |

## Dependencies
- Payment Provider (authorization), Auth0 (merchant tokens), Okta SSO (staff)
- RDS PostgreSQL, Redis, SQS (added in PR #31)

## Compliance
- SOC 2 and PCI scope reduction: card data never enters Acme systems.
- Outbound webhooks signed and SSRF-validated (see ADR 0002).
