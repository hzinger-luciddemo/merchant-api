# Merchant API - Data Flow and Trust Boundaries

Trust boundaries: **TB1** Internet / external parties. **TB2** Edge / DMZ (load balancer, WAF). **TB3** Private application tier (ECS, data stores).

```mermaid
flowchart LR
    subgraph TB1["TB1 - Internet / External"]
        MER["Merchants"]
        PAY["Payment Provider"]
    end
    subgraph TB2["TB2 - Edge / DMZ"]
        ALB["ALB + WAF"]
    end
    subgraph TB3["TB3 - Private application tier"]
        API["API Service (ECS)"]
        DB[("Orders DB")]
        CACHE[("Redis")]
    end
    MER -->|"Flow 1: REST, HTTPS TLS 1.2, OAuth token"| ALB
    ALB -->|"Flow 2: forwarded requests, mTLS"| API
    API -->|"Flow 3: SQL, TLS"| DB
    API -->|"Flow 4: cache reads and writes"| CACHE
    API -->|"Flow 5: payment auth, HTTPS via NAT"| PAY
```

## Flow table
| Flow | From | To | Data | Classification | Protocol | AuthN |
|---|---|---|---|---|---|---|
| 1 | Merchants | ALB + WAF | Orders, products | Confidential | HTTPS, TLS 1.2 | OAuth token (Auth0) |
| 2 | ALB + WAF | API Service | Forwarded requests | Confidential | mTLS | Service identity |
| 3 | API Service | Orders DB | Orders | Confidential | SQL over TLS | DB credentials |
| 4 | API Service | Redis | Cached responses | Internal | Redis over TLS | Auth token |
| 5 | API Service | Payment Provider | Payment authorization (tokens only) | Restricted | HTTPS via NAT | Provider API key |

## Controls
- WAF rate limiting at the edge; OAuth token validation in the API.
- Database reachable only from the application subnet; encrypted at rest.
- Egress to the payment provider only via NAT gateway with an allow-list.
