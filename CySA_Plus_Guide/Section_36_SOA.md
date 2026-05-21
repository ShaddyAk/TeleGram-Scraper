# Section 36: Service-Oriented Architecture (SOA)

---

## Core Concept

Service-Oriented Architecture (SOA) is a software design approach where applications are built as collections of loosely coupled, interoperable services that communicate over a network. Modern evolution: **microservices.** Understanding SOA security is critical because most modern enterprise applications use this architecture.

**ELI5:** Instead of one giant monolithic application (like one massive restaurant kitchen doing everything), SOA breaks it into specialized services — one for grilling, one for salads, one for desserts — each operating independently but working together to serve the customer.

---

## Detailed Breakdown

### 1. SOA vs. Monolithic vs. Microservices

| Architecture | Description | Security Implications |
|-------------|-------------|----------------------|
| **Monolithic** | Single, unified application | One breach = everything compromised; but simpler to secure |
| **SOA** | Services communicate via enterprise service bus (ESB) | More attack surface; need inter-service security |
| **Microservices** | Small, independent services with APIs | Many more communication paths to secure; distributed trust |

---

### 2. Key SOA Components

| Component | Purpose |
|-----------|---------|
| **Services** | Self-contained business functions (e.g., payment service, user service) |
| **Service Bus (ESB)** | Middleware that routes messages between services |
| **Service Registry** | Directory of available services and their locations |
| **API Gateway** | Single entry point that routes, authenticates, and rate-limits API requests |
| **Message Queue** | Asynchronous communication between services (decouple sender/receiver) |
| **Orchestrator** | Coordinates multi-service workflows |

---

### 3. Communication Patterns

| Pattern | Type | Example Protocol |
|---------|------|-----------------|
| **REST (Representational State Transfer)** | Synchronous, HTTP-based | HTTPS with JSON |
| **SOAP (Simple Object Access Protocol)** | Synchronous, XML-based | HTTPS with XML |
| **GraphQL** | Synchronous, flexible queries | HTTPS |
| **gRPC** | Synchronous, binary protocol | HTTP/2 with Protocol Buffers |
| **Message Queues** | Asynchronous | RabbitMQ, Apache Kafka, AWS SQS |
| **Event-Driven** | Asynchronous, publish/subscribe | Apache Kafka, AWS SNS |

---

### 4. API Security

**APIs are the backbone of SOA — and the #1 target.**

#### Common API Vulnerabilities:

| Vulnerability | Description |
|--------------|-------------|
| **Broken Object-Level Auth (BOLA)** | Accessing other users' objects via API (like IDOR) |
| **Broken Authentication** | Weak API key management, no token expiration |
| **Excessive Data Exposure** | API returns more data than client needs |
| **Lack of Rate Limiting** | No throttling = brute force, DoS |
| **Broken Function-Level Auth** | Accessing admin API endpoints as regular user |
| **Mass Assignment** | Modifying fields the API shouldn't allow |
| **Injection** | SQL/NoSQL/Command injection via API parameters |

#### API Security Best Practices:

| Control | Implementation |
|---------|---------------|
| **Authentication** | OAuth 2.0 + JWT tokens (never API keys in URLs) |
| **Authorization** | Check permissions on EVERY endpoint |
| **Rate Limiting** | Throttle requests per user/IP/API key |
| **Input Validation** | Validate all parameters, reject unexpected fields |
| **Encryption** | TLS 1.3 for all API traffic |
| **API Gateway** | Centralized authentication, logging, rate limiting |
| **Versioning** | Deprecate old versions securely |
| **Logging** | Log all API calls for monitoring |
| **Schema Validation** | Enforce request/response schemas |

---

### 5. Microservices Security Challenges

| Challenge | Description | Mitigation |
|-----------|-------------|-----------|
| **Large attack surface** | Many services = many endpoints | API gateway, service mesh |
| **Service-to-service auth** | How do services trust each other? | Mutual TLS (mTLS), service mesh |
| **Distributed secrets** | Each service needs credentials | Centralized secret management (Vault) |
| **Inconsistent security** | Different teams build services differently | Shared security libraries, standards |
| **Lateral movement** | Compromise one service, pivot to others | Network policies, microsegmentation |
| **Distributed logging** | Logs spread across many services | Centralized logging (ELK, Splunk) |
| **Container vulnerabilities** | Services run in containers | Image scanning, runtime security |

---

### 6. Service Mesh

**What:** A dedicated infrastructure layer that handles service-to-service communication, security, and observability.

**Examples:** Istio, Linkerd, Consul Connect

**Security Features:**
- **Mutual TLS (mTLS)** — Automatic encryption between all services
- **Authorization policies** — Fine-grained access control between services
- **Traffic encryption** — All east-west traffic encrypted by default
- **Observability** — Full visibility into service communication
- **Rate limiting** — Per-service throttling

**ELI5:** A service mesh is like hiring a security team that stands between every pair of offices in a building, checking badges, encrypting messages, and logging who talks to whom.

---

### 7. Message Queue Security

| Queue System | Use Case | Security Controls |
|-------------|----------|-------------------|
| **RabbitMQ** | Traditional message broker | TLS, SASL authentication, ACLs |
| **Apache Kafka** | Event streaming | TLS, SASL, ACLs, encryption at rest |
| **AWS SQS** | Cloud message queue | IAM policies, encryption (SSE-SQS/KMS) |
| **Redis** | Cache and pub/sub | AUTH command, TLS, ACLs (Redis 6+) |

**Risks:**
- Message interception (encrypt in transit)
- Message tampering (integrity checks, signing)
- Unauthorized access (authentication, authorization)
- Message replay (message IDs, timestamps)
- Poisoned messages (input validation by consumers)

---

### 8. SOAP-Specific Security

| Standard | Purpose |
|----------|---------|
| **WS-Security** | Message-level security (encryption, signatures) |
| **WS-Trust** | Security token exchange |
| **WS-Federation** | Identity federation across organizations |
| **WS-Policy** | Declares security requirements |
| **XML Signature** | Digital signatures for XML messages |
| **XML Encryption** | Encrypts XML message content |

**SOAP Vulnerabilities:**
- XML External Entity (XXE)
- XML bombs (billion laughs DoS)
- WSDL exposure (reveals all operations)
- SOAP injection

---

### 9. REST API Security Specifics

**Authentication Methods:**

| Method | Security Level | Use Case |
|--------|---------------|----------|
| **API Keys** | Low (easily leaked) | Public APIs with rate limiting |
| **OAuth 2.0 + JWT** | High | Production applications |
| **Mutual TLS** | Very High | Service-to-service |
| **Basic Auth (over TLS)** | Moderate | Simple internal APIs |
| **HMAC signatures** | High | Webhook verification |

**JWT (JSON Web Token) Security:**
- Always validate signature
- Check expiration (exp claim)
- Validate issuer and audience
- Use short-lived tokens
- Never store sensitive data in payload (it's only base64, not encrypted)
- Use asymmetric signing (RS256) over symmetric (HS256) for public APIs

---

### 10. Zero Trust in SOA

**Applied to services:**
- Every service authenticates to every other service (mTLS)
- Authorization is checked on every request
- Network location doesn't grant trust
- All traffic is encrypted (even internal)
- Continuous validation, not just at connection time

---

## SOC L1 Analogy

**Scenario:** Alert — "Unusual API call volume: Payment service making 10,000 requests/minute to User service"

1. Normal baseline for Payment->User is ~100 req/min
2. 100x spike could indicate: compromised service, data exfiltration, or DDoS
3. Check API gateway logs: What data is being requested?
4. Check if the Payment service was recently deployed (new version bug?)
5. Check for authentication anomalies (is the service using a valid token?)
6. If suspicious: Rate limit the service, investigate for compromise

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| SOA components | "SARGE" = Services, API Gateway, Registry, Gateway, ESB |
| API security controls | "ARRIVE" = Auth, Rate limit, Input validation, Versioning, Encryption |
| Service mesh benefits | "MATOR" = mTLS, Authorization, Traffic encryption, Observability, Rate limiting |
| REST auth methods | "BOMB" = Basic, OAuth, Mutual TLS, API Keys (increasing security) |
| JWT risks | "Base64 is encoding, NOT encryption — payload is readable" |
| Microservices challenge | "More services = more doors to lock" |
| SOAP security | "WS-Security wraps the message in armor" |

---

## 5 Practice Questions

### Question 1
An organization's microservices architecture allows any internal service to communicate with any other service without authentication. An attacker compromises one service. What is the PRIMARY risk?

A) The attacker can only affect the compromised service  
B) The attacker can laterally move to any other service without restriction  
C) The cloud provider will automatically contain the breach  
D) API rate limiting will prevent further access

### Question 2
Which technology provides automatic mutual TLS between microservices without requiring application code changes?

A) WAF  
B) API Gateway  
C) Service Mesh  
D) Load Balancer

### Question 3
An API returns full user objects including SSN and credit card numbers, even when the mobile app only needs name and email. Which OWASP API vulnerability is this?

A) Broken Object-Level Authorization  
B) Excessive Data Exposure  
C) Injection  
D) Broken Authentication

### Question 4
A developer stores an API secret key directly in the JWT payload for convenience. Why is this a security concern?

A) JWTs are limited to 256 characters  
B) JWT payloads are only base64-encoded (not encrypted) and can be easily decoded by anyone  
C) JWTs cannot contain string values  
D) API keys in JWTs improve performance

### Question 5
Which component in a microservices architecture provides centralized authentication, rate limiting, and request routing as a single entry point?

A) Service Mesh  
B) Message Queue  
C) API Gateway  
D) Container Orchestrator

---

## Answer Key

**Q1: B)** Without service-to-service authentication, compromising one service provides unrestricted access to all others (lateral movement).

**Q2: C)** Service Mesh (Istio, Linkerd) automatically injects sidecar proxies that handle mTLS without code changes.

**Q3: B)** Excessive Data Exposure — API returns more data than needed. Fix: return only required fields per endpoint/consumer.

**Q4: B)** JWT payload is base64-encoded, NOT encrypted. Anyone can decode and read the payload. Secrets should NEVER be stored in JWT claims.

**Q5: C)** API Gateway = centralized entry point handling authentication, authorization, rate limiting, and routing.
