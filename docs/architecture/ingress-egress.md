# Merchant API - Ingress and Egress

Every network path into and out of the Merchant API. Sources: `infra/terraform/network.tf`, `openapi.yaml`.

## Ingress
| ID | Source | Destination | Port / protocol | Control | Purpose |
|---|---|---|---|---|---|
| IN-1 | Merchants (internet) | ALB + WAF | 443 / HTTPS | WAF rate limit, TLS 1.2, OAuth token | REST API (now includes `/v1/webhook-subscriptions`) |
| IN-2 | Support Staff | ALB + WAF (admin paths) | 443 / HTTPS | Okta SSO, corporate IP allow-list | Admin console |
| IN-3 | ALB | API Service (ECS) | 8080 / mTLS | Security group from ALB only | Forwarded requests |

## Egress
| ID | Source | Destination | Port / protocol | Control | Purpose |
|---|---|---|---|---|---|
| EG-1 | API Service | Payment Provider | 443 / HTTPS | NAT gateway, allow-listed host | Payment authorization |
| EG-2 | API Service | Auth0 (JWKS) | 443 / HTTPS | NAT gateway, allow-listed host | Token validation keys |
| EG-3 | Webhook Dispatcher | Partner-hosted endpoints (customer-supplied) | 443 / HTTPS | NAT gateway, https only, SSRF validation, HMAC-SHA256 signing, 3 retries | Order event webhooks (PR #31) |

## Rules
- No other internet egress from private subnets.
- New egress requires a row here, a named owner and a security review.
