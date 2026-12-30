# Merchant API - System Context

The Merchant API lets merchants manage products and orders and read order history, and notifies partners of order events through outbound webhooks.

```mermaid
flowchart LR
    MER["Merchants"] -->|"REST over HTTPS"| API
    ADM["Support Staff"] -->|"admin console"| API
    subgraph MAPI["Merchant API"]
        API["API Service (ECS)"] -->|"read and write"| DB[("Orders DB (RDS PostgreSQL)")]
        API -->|"cache"| CACHE[("Redis")]
        API -->|"order events"| Q[("SQS Webhook Queue")]
        Q --> WH["Webhook Dispatcher (ECS)"]
    end
    API -->|"payment authorization"| PAY["Payment Provider"]
    WH -->|"signed order event webhooks"| PEP["Partner Endpoints"]
    OKTA["Okta SSO"] -->|"authenticates staff"| API
    AUTH["Auth0"] -->|"issues merchant tokens"| API
```

## Components
- **API Service (ECS)**: REST API for products, orders and webhook subscriptions (`src/merchant_api/`, `openapi.yaml`).
- **Orders DB (RDS PostgreSQL)**: system of record (`infra/terraform/data.tf`).
- **Redis**: response cache.
- **SQS Webhook Queue** (new, PR #31): buffers order events, with a dead-letter queue (`infra/terraform/webhooks.tf`).
- **Webhook Dispatcher (ECS)** (new, PR #31): delivers signed webhooks to partners (`src/merchant_api/webhooks/`).
- **Partner Endpoints** (new, PR #31): external, partner-hosted receivers.
- **Payment Provider**: external payment authorization.
- **Auth0 / Okta SSO**: merchant and staff identity.
