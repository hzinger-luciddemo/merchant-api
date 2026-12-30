# Merchant API - System Context

The Merchant API lets merchants manage products and orders and read order history.

```mermaid
flowchart LR
    MER["Merchants"] -->|"REST over HTTPS"| API
    ADM["Support Staff"] -->|"admin console"| API
    subgraph MAPI["Merchant API"]
        API["API Service (ECS)"] -->|"read and write"| DB[("Orders DB (RDS PostgreSQL)")]
        API -->|"cache"| CACHE[("Redis")]
    end
    API -->|"payment authorization"| PAY["Payment Provider"]
    OKTA["Okta SSO"] -->|"authenticates staff"| API
    AUTH["Auth0"] -->|"issues merchant tokens"| API
```

## Components
- **API Service (ECS)**: REST API for products and orders (`src/merchant_api/`, `openapi.yaml`).
- **Orders DB (RDS PostgreSQL)**: system of record (`infra/terraform/data.tf`).
- **Redis**: response cache.
- **Payment Provider**: external payment authorization.
- **Auth0 / Okta SSO**: merchant and staff identity.
