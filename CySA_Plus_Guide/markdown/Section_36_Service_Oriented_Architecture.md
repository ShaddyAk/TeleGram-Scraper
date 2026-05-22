# Section 36: Service-Oriented Architecture (SOA)

## Section Title & Core Concept

**Core Concept:** *Service-Oriented Architecture* is a design pattern where applications are built from **loosely coupled, reusable services** that talk over the network — instead of one giant monolithic codebase. SOA evolved into **microservices**, **APIs**, and the cloud-native world of today. CySA+ tests SOA in two ways: (1) the *protocols and styles* — SOAP, REST, GraphQL, gRPC, and (2) **how to secure them** — authentication tokens, API gateways, mTLS, schema validation, throttling, and message-level security.

---

## Detailed Breakdown

### 1. Why Service-Oriented Architecture?

A monolith is one big building. SOA is a city of small buildings each doing one job, connected by roads (the network). Benefits:
- **Reusability** — payment service used by web, mobile, partners.
- **Independent deployment** — update one service without redeploying the universe.
- **Scalability** — scale only the busy services.
- **Polyglot** — write each in the language that fits.

Costs:
- **Distributed system complexity** (every service is a network call that can fail).
- **Larger attack surface** (more endpoints).
- **Harder observability** (need tracing).

### 2. SOA Building Blocks

| Term | Plain English |
|---|---|
| **Service** | A self-contained capability (Order, Payment, Auth) |
| **Service Consumer / Client** | Another service or app that calls it |
| **Service Provider** | Owns and exposes the service |
| **Service Contract** | The interface description (WSDL, OpenAPI, gRPC `.proto`) |
| **Service Registry / Discovery** | Where consumers find providers (Consul, Eureka, AWS Cloud Map, Kubernetes DNS) |
| **Enterprise Service Bus (ESB)** | Older middleware that routes/transforms SOAP messages |
| **API Gateway** | Modern edge for REST/GraphQL with auth, throttling, routing |
| **Service Mesh** | Sidecar proxy layer for service-to-service traffic (Istio, Linkerd, Consul Connect) |

### 3. SOAP vs REST vs GraphQL vs gRPC (the *favorite* exam comparison)

#### A. SOAP (Simple Object Access Protocol)
- **XML-based**, runs over HTTP, SMTP, JMS.
- Strict contracts via **WSDL**.
- Built-in standards stack: **WS-Security (XML signatures + encryption), WS-Trust, WS-Federation, WS-ReliableMessaging**.
- Heavyweight; common in legacy enterprise (banking, telecoms, government).
- Includes message-level security (signed/encrypted body) — survives gateways unlike TLS-only.

#### B. REST (Representational State Transfer)
- **Architectural style**, not a protocol — usually JSON over HTTPS.
- HTTP verbs: **GET (safe, idempotent) / POST (create) / PUT (replace, idempotent) / PATCH (modify) / DELETE (idempotent)**.
- Stateless: each request carries auth + context.
- Resources via URLs: `/customers/123/orders/456`.
- Popular auth: **OAuth 2.0 + OpenID Connect**, API keys, JWT bearer tokens.
- Specification: **OpenAPI 3.x (Swagger)**.

#### C. GraphQL
- Single endpoint, client specifies the shape of needed data (no over/under-fetching).
- Has **queries, mutations, subscriptions**.
- Risks: introspection leakage, query depth/complexity DoS, alias-based abuse.
- Mitigations: depth limits, complexity analysis, persisted queries, disable introspection in prod.

#### D. gRPC (Google RPC)
- Binary **Protocol Buffers** over HTTP/2.
- Schema-first via `.proto`.
- Streaming (unary, server-streaming, client-streaming, bidirectional).
- Strongly typed, fast — popular for service-to-service inside a cluster.
- Defaults to **TLS**; mTLS easy via service mesh.

#### E. Other styles to recognize
- **Webhooks** — provider POSTs events to consumer URLs (verify signature, validate origin).
- **WebSockets** — bidirectional persistent connection (chat, dashboards).
- **Server-Sent Events (SSE)** — one-way streaming from server.
- **Asynchronous messaging / Event-driven** — Kafka, RabbitMQ, AWS SNS/SQS, Azure Service Bus, Google Pub/Sub.

### 4. Comparison Cheat Sheet

| Feature | SOAP | REST | GraphQL | gRPC |
|---|---|---|---|---|
| Format | XML | JSON | JSON | Protobuf (binary) |
| Transport | HTTP/SMTP/JMS | HTTPS | HTTPS | HTTP/2 |
| Schema | WSDL | OpenAPI (optional) | SDL (built-in) | `.proto` |
| Security stack | WS-Security, mTLS | OAuth/OIDC, API keys | OAuth/JWT | mTLS, JWT |
| Strength | Enterprise reliability, message-level security | Simplicity, ubiquity | Flexible queries | Performance, polyglot internal RPC |
| Weakness | Verbose, heavy | Loose contract by default | DoS via complex queries, introspection leaks | Browser support tougher (gRPC-Web needed) |

### 5. Web Services Standards (the WS-* stack)

If a question mentions any **WS-*** standard, it's almost certainly SOAP-related:

- **WS-Security** — XML Signature + XML Encryption at the message level.
- **WS-Trust** — security token issuance (STS).
- **WS-Federation** — federated identity for SOAP services.
- **WS-Policy** — declares service requirements.
- **WS-ReliableMessaging** — guaranteed delivery.
- **SAML** assertions are commonly carried in SOAP via WS-Security.

### 6. API Security Best Practices (CySA+ favorites)

These map directly to the **OWASP API Top 10** (Section 33):

1. **Authenticate every request** — OAuth 2.0 + OIDC with short-lived JWTs, mTLS for B2B.
2. **Authorize per-object** — server-side check (BOLA / API1).
3. **Validate input** — strict schemas (OpenAPI, JSON Schema, gRPC `.proto`).
4. **Rate-limit & throttle** — per-key, per-IP, burst + sustained.
5. **Output filter** — never return more fields than needed (mass-assignment defense).
6. **TLS 1.2/1.3 only**, with certificate pinning for sensitive clients.
7. **API Gateway** as choke point: AWS API Gateway, Apigee, Kong, Azure APIM, Mulesoft.
8. **WAF / Bot management** in front of public APIs.
9. **Audit logs** — every privileged action with subject, object, action, result, time, source IP.
10. **Inventory** all endpoints (shadow / zombie / orphan APIs are OWASP API #9).
11. **Secret rotation** — keys, JWT signing keys (use JWKS endpoint).
12. **Schema fuzzing** in CI (e.g., Schemathesis, Stoplight Spectral).

### 7. JWT (JSON Web Token) — Read it like a pro

A JWT is `header.payload.signature` (Base64URL).
- **Header**: alg, typ.
- **Payload**: claims — `iss` (issuer), `sub` (subject), `aud` (audience), `exp` (expiration), `nbf` (not-before), `iat` (issued-at), `jti` (token ID), plus app claims.
- **Signature**: HMAC or asymmetric (RS256/ES256).

**Common JWT pitfalls:**
- **`alg: none`** accepted by buggy libraries — always pin algorithm.
- **HS256 vs RS256 confusion** — server signs with private key but verifies with public; if it accepts `alg: HS256` using the *public key* as a shared secret, attacker forges tokens.
- **Long expiration** — tokens stolen = long-lived takeover. Use short TTL + refresh tokens.
- **Sensitive data in payload** — JWTs are *signed*, not *encrypted* (use JWE if you need encryption).
- **Missing `aud`/`iss` checks** — token reuse across services.

### 8. mTLS (Mutual TLS)

- Both client and server present X.509 certificates.
- Common in service mesh (Istio mTLS auto-rotates short-lived certs via SPIFFE IDs).
- Provides authentication *and* in-transit confidentiality + integrity.
- Replaces "bearer token" trust with cryptographic identity at the connection layer.

### 9. ESB vs API Gateway vs Service Mesh

| Layer | Era | Job |
|---|---|---|
| **ESB** | 2005–2015 | Heavy SOAP routing/transformation, business orchestration |
| **API Gateway** | 2012– | North-south edge for REST/GraphQL/gRPC, auth, throttling, routing |
| **Service Mesh** | 2017– | East-west service-to-service mTLS, observability, retries, circuit breaking |

ESB + API Gateway + Mesh can coexist; they solve different problems.

### 10. Common SOA Threats

- **Insecure direct object reference at API level** (BOLA).
- **Mass-assignment** — client sends `{"role":"admin"}` and server saves it.
- **Replay attacks** — capture a signed token / message and resend.
- **Message tampering** without integrity protection.
- **XML External Entity (XXE)** in SOAP/XML parsers.
- **XML Bomb / Billion Laughs** DoS.
- **GraphQL introspection** revealing schema → tailored attacks.
- **Server-side request forgery** in webhook subscribers.
- **Token leakage** via referer headers, logs, browser history.
- **API key in mobile app** binary — extractable.
- **Shadow APIs** — undocumented endpoints from old versions still live.

### 11. Observability — Logs, Metrics, Traces

- **Structured logs** (JSON) per service.
- **Metrics** (Prometheus, CloudWatch).
- **Distributed tracing** (OpenTelemetry, Jaeger, AWS X-Ray) — follow a request through multiple services via a trace ID.
- **Correlation ID** propagated across calls is essential for SIEM correlation.

---

## SOC L1 Analogy

**Splunk alert:** *"API gateway saw 5,000 requests/min from a single IP to `/graphql` with deeply nested queries (`__schema { types { fields { type { fields ... }}}}`)."*

1. **Diagnosis:** GraphQL introspection + likely query-depth abuse — recon.
2. Confirm via **gateway logs** that depth/complexity exceeds policy.
3. **Mitigation:**
   - Enable **depth limiting** and **complexity scoring**.
   - **Disable introspection** in production.
   - **Rate limit** per token/IP at the gateway.
   - **Persisted queries** — pre-register accepted queries, reject ad-hoc.
4. Pivot to **identity logs**: was the JWT token compromised? Was the source IP from a known scraper ASN?
5. **MITRE ATT&CK**: T1190 / T1592 (active scanning).
6. **Long term:** ensure **API gateway**, **mTLS** for backend hops, **OAuth scope checks per resolver**, and **inventory** endpoints in your CMDB so shadow GraphQL doesn't sneak past WAF.

This is the modern face of SOA security: a gateway alert leading to schema-level mitigations and architectural improvements.

---

## Mnemonics / Cheat Sheet

- **SOA building blocks:** **"Provider-Consumer-Contract-Registry-Bus/Gateway/Mesh"**.
- **API styles compared:** **"SOAP-XML / REST-JSON / GraphQL-shape / gRPC-Protobuf"**.
- **HTTP verb properties:** **"GET = safe & idempotent, POST = neither, PUT/DELETE = idempotent only, PATCH = depends"**.
- **WS-* = SOAP family** ("**WS = Web Services SOAP**").
- **JWT three parts:** "**Header. Payload. Signature**" → "**HPS triplet**".
- **JWT danger trio:** "**alg=none / HS256-RS256 swap / no exp**".
- **API Gateway = North-South; Service Mesh = East-West**.
- **GraphQL DoS defenses:** "**Depth-Complexity-Persisted-Disable Introspection**" (DCPD).
- **REST states matter:** "**Statelessness = each request brings its own context**."
- **mTLS = "Both sides present a cert"**.

---

## 5 Practice Questions

**Q1.** A SOC analyst is reviewing logs of a legacy banking service. Messages are XML with `<wsse:Security>` elements containing digital signatures and encrypted bodies. Which API style is in use, and which security framework?
A. REST with OAuth 2.0
B. SOAP with WS-Security
C. GraphQL with persisted queries
D. gRPC with mTLS

**Q2.** A penetration tester sends `{"alg":"none"}` JWTs to an authentication service and is granted access. Which design failure is responsible?
A. The service correctly enforced algorithm pinning
B. The service accepts unsigned tokens because it does not pin and verify the expected algorithm
C. JWTs cannot use `alg:none` ever
D. The signature algorithm is irrelevant if the payload is encoded

**Q3.** Which control set is the BEST first defense for a public REST API against credential abuse and DoS?
A. Disable HTTPS to reduce overhead, allow unlimited requests
B. Enforce TLS 1.2/1.3, OAuth 2.0 with short-lived tokens, per-key rate limiting at an API Gateway
C. Use a single shared API key emailed to all customers
D. Only run a WAF without authentication

**Q4.** Which technology is purpose-built for east-west, service-to-service mTLS and observability inside a Kubernetes cluster?
A. AWS API Gateway
B. Enterprise Service Bus (ESB)
C. Service Mesh (e.g., Istio, Linkerd)
D. Web Application Firewall

**Q5.** A GraphQL API in production allows full schema introspection and accepts deeply nested queries with no limits. Which combination of mitigations BEST addresses the resulting risks?
A. Disable HTTPS to simplify caching
B. Disable introspection in production, enforce query depth and complexity limits, and use persisted queries
C. Increase the database connection pool
D. Replace GraphQL with SOAP entirely

---

### Answer Key & Detailed Explanations

**Q1 — B. SOAP with WS-Security.**
`<wsse:Security>` is the WS-Security XML namespace, used to attach signatures and encryption to SOAP messages. REST + OAuth (A) wouldn't use XML envelopes. GraphQL (C) is JSON. gRPC + mTLS (D) is binary Protobuf — also no `<wsse>` element.

**Q2 — B. The service accepts unsigned tokens because it does not pin and verify the expected algorithm.**
`alg:none` is a real algorithm in the JWT spec but should be rejected by libraries unless explicitly opted into. The vulnerable service fails to pin the expected `alg` (e.g., RS256) at verification. (A) is the secure state. (C) is incorrect — `alg:none` exists in the spec. (D) ignores the entire purpose of the signature.

**Q3 — B. Enforce TLS 1.2/1.3, OAuth 2.0 with short-lived tokens, per-key rate limiting at an API Gateway.**
Defense-in-depth for public APIs: encryption in transit, modern token-based auth with short TTL, and rate limiting at the edge. (A), (C), and (D) all weaken security or omit critical layers.

**Q4 — C. Service Mesh (e.g., Istio, Linkerd).**
A service mesh injects sidecar proxies for service-to-service traffic, providing automatic mTLS, traffic policies, retries, and observability — exactly the east-west use case. API Gateway (A) is north-south. ESB (B) is older heavy middleware, not Kubernetes-native. WAF (D) is HTTP application-layer protection at the edge.

**Q5 — B. Disable introspection in production, enforce query depth and complexity limits, and use persisted queries.**
These are the textbook GraphQL mitigations: introspection-off prevents schema reconnaissance, depth/complexity limits prevent DoS, persisted queries restrict ad-hoc shapes to a vetted allow-list. Disabling HTTPS (A) is the opposite of secure. Connection pool sizing (C) doesn't address the query abuse. Replacing technology wholesale (D) is over-correction.

---

> **Section 36 takeaway for the exam:** Distinguish **SOAP / REST / GraphQL / gRPC** by format and security stack. Memorize the **JWT structure + danger trio**, **API Gateway vs Service Mesh** roles, **WS-Security** as the SOAP message-level security family, and the **OWASP API Top 10** mappings. Treat every API question as: *(Identity? Validation? Rate-limit? Logging? Encryption?)* — the answer is usually the option that adds the most of those layers.
