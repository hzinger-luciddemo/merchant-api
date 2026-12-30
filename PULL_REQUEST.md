# PR #31: Outbound webhooks for order events

## Summary
- New Webhook Dispatcher (ECS) and SQS queue with dead-letter queue (`src/merchant_api/webhooks/`, `infra/terraform/webhooks.tf`).
- New egress to partner-hosted endpoints: HMAC-SHA256 signed, 3 retries, SSRF validation (`infra/terraform/network.tf`).
- New public endpoints `GET/POST /v1/webhook-subscriptions` (`openapi.yaml`, version 1.5.0).
- New dependency: `boto3`. ADR 0002 records the decision.

## Changed files
- `src/merchant_api/webhooks/dispatcher.py`, `signing.py`, `ssrf.py` (new)
- `infra/terraform/webhooks.tf` (new), `infra/terraform/network.tf`
- `openapi.yaml`, `requirements.txt`
- `docs/adr/0002-outbound-order-webhooks.md` (new)
- `docs/architecture/system-context.md`, `data-flow-trust-boundary.md`, `ingress-egress.md`, `product-card.md`

## Architecture impact (by meaning, not by file)
- **System Context**: new Webhook Dispatcher, SQS Webhook Queue and Partner Endpoints.
- **Data Flow and Trust Boundary**: new flows 6, 6b and 7; new TB3 to TB1 crossing; new controls.
- **Ingress/Egress**: new egress EG-3 and a new public endpoint surface (IN-1). Lucid artifact not yet generated.
