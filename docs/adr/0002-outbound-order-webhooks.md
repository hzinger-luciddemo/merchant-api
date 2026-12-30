# ADR 0002: Outbound webhooks for order events

Status: Accepted (PR #31)

## Context
Partners poll the orders endpoint to learn about changes. They want push notifications.

## Decision
Publish order events to an SQS queue (with a dead-letter queue) and deliver them with a separate Webhook Dispatcher service on ECS. Webhooks are HMAC-SHA256 signed, retried 3 times, and destination URLs are validated against SSRF (https only, no private, loopback, link-local or metadata addresses). Partners register endpoints through `POST /v1/webhook-subscriptions`.

## Consequences
- New internal components (queue, dispatcher) and a new egress path to customer-supplied hosts (EG-3), crossing TB3 to TB1.
- Partner-supplied URLs make egress allow-listing by host impractical; SSRF validation and signing are the compensating controls.
- Architecture artifacts affected: System Context, Data Flow and Trust Boundary, Ingress/Egress.
