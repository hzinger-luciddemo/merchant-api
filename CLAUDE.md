# Guidance for AI agents working in this repo

## Architecture artifacts
- `docs/architecture/*.md` are the source of truth for the Lucid artifacts in `lucid-map.yml`. Never edit published Lucid documents directly.
- When a change adds, removes or renames a service, queue, external system, endpoint, data flow, network path or trust-boundary crossing, update every affected doc in the same PR, even if the change is only in code, OpenAPI or Terraform.
- Keep Mermaid node labels stable (the Lucid sync matches by label). Add new flows with new numbers; do not renumber.

## What triggers which artifact
- System Context: new or removed services, queues, external systems, identity providers.
- Data Flow and Trust Boundary: new or changed data movement, protocol, authentication or boundary crossing.
- Ingress/Egress: security groups, ALB/WAF rules, NAT or egress allow-lists, and the OpenAPI endpoint surface.
One change often touches several artifacts. Decide by meaning, not only by path.

## Conventions
- Python 3.11, FastAPI, type hints, `ruff`. All endpoints are in `openapi.yaml`.
- Every outbound call to a third party is documented in `ingress-egress.md` with an owner.
- Record significant decisions as ADRs in `docs/adr/`.
