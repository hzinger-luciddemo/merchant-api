# Architecture artifacts

Standard Acme artifacts for an API application. Source docs here; governed copies in Lucid.

| Artifact | Source doc | Lucid template | Status |
|---|---|---|---|
| Product Card | `product-card.md` | Product Card | Maintained as markdown only |
| System Context | `system-context.md` | System Context | Synced to Lucid |
| Data Flow and Trust Boundary | `data-flow-trust-boundary.md` | Data Flow and Trust Boundary | Synced to Lucid |
| Ingress / Egress | `ingress-egress.md` | Ingress/Egress | Source ready, Lucid artifact not yet generated |

Not yet required: network deployment, authentication workflow.

## Review flow
1. Change lands in GitHub (code, OpenAPI, Terraform or docs).
2. Affected artifacts are identified (`lucid-map.yml` triggers and `CLAUDE.md`).
3. A Lucid draft of each affected artifact is created and updated.
4. The owner reviews, submits for approval and publishes. Nothing is published automatically.
