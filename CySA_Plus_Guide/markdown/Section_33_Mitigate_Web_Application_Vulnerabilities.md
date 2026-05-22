# Section 33: Mitigate Web Application Vulnerabilities and Attacks

## Section Title & Core Concept

**Core Concept:** Web applications are the *front door* of nearly every modern business — and the most-attacked attack surface on the internet. The **OWASP Top 10** is the master list of the most common, highest-impact web bugs and the centerpiece of this CySA+ section. You must know each category by name, by example, by detection signature in a SIEM/WAF, and by mitigation. Beyond OWASP, the exam covers session management, cookies, CORS, CSP, HSTS, clickjacking, file uploads, web shells, the OWASP **API** Top 10, and email authentication (SPF / DKIM / DMARC).

---

## Detailed Breakdown

### 1. The OWASP Top 10 (2021, with 2025 RC updates referenced)

Memorize the **current 2021** list — that is what CySA+ tests today. (OWASP 2025 RC is converging; differences noted below.)

| # | Category | Plain English |
|---|---|---|
| **A01** | **Broken Access Control** | Users access things they shouldn't (IDOR, missing auth checks). |
| **A02** | **Cryptographic Failures** | Weak/missing encryption, exposed sensitive data. |
| **A03** | **Injection** | SQLi, command, LDAP, NoSQL, XPath injection. |
| **A04** | **Insecure Design** | Threat-modeling failures baked into architecture. |
| **A05** | **Security Misconfiguration** | Default creds, verbose errors, open S3 buckets. |
| **A06** | **Vulnerable & Outdated Components** | Old libraries, unpatched frameworks (Log4Shell). |
| **A07** | **Identification & Authentication Failures** | Weak passwords, no MFA, session fixation. |
| **A08** | **Software & Data Integrity Failures** | Unsigned updates, insecure CI/CD, untrusted deserialization. |
| **A09** | **Security Logging & Monitoring Failures** | No logs = no detection = no IR. |
| **A10** | **Server-Side Request Forgery (SSRF)** | App fetches attacker-controlled URLs. |

(2025 RC introduces categories like *"Mishandling of Exceptional Conditions"* and renames a few, but the underlying bugs are identical.)

### 2. Deep Dives — The Most-Tested OWASP Categories

#### A. Injection (SQLi as the flagship)

```sql
-- Vulnerable
"SELECT * FROM users WHERE name='" + userInput + "'"
-- Attacker input
' OR 1=1--
```

**Types of SQL Injection:**
- **In-band** (classic) — error-based, UNION-based.
- **Blind / Inferential** — no visible output; boolean-based or time-based (`SLEEP(5)`).
- **Out-of-band** — exfiltration via DNS or HTTP callback.

**Mitigation (in priority order):**
1. **Parameterized queries / Prepared statements** — the *only* complete fix.
2. **Stored procedures** (only if they don't internally concatenate).
3. **ORM** with proper bind parameters.
4. **Input validation / allow-listing** as defense-in-depth.
5. **WAF** with SQLi signatures — virtual patch only.
6. **Least-privilege DB account**.

Other injection variants follow the same pattern: never concatenate untrusted strings into a parser. Use parameterized APIs (`exec*()` arrays for OS, `LDAP filter escape`, `DocumentBuilder.setFeature` for XXE-safe XML).

#### B. Cross-Site Scripting (XSS)
Attacker-supplied JavaScript runs in the victim's browser.

| Type | Where the script lives | Detection |
|---|---|---|
| **Stored / Persistent** | Database (forum post, profile) | Highest impact |
| **Reflected** | URL/parameter, echoed back | Phishing-link delivery |
| **DOM-based** | Client-side JS handling URL fragments | Hardest to detect server-side |

**Mitigation:**
- **Output encoding** appropriate to context: HTML body, attribute, JS, CSS, URL.
- **Content Security Policy (CSP)** headers (`default-src 'self'; script-src 'self' 'nonce-...'`).
- **Frameworks** that auto-escape (React, Angular, Vue) — but `dangerouslySetInnerHTML` cancels that.
- **HttpOnly + Secure + SameSite cookies** to limit theft impact.
- **Input validation** as defense-in-depth.

#### C. Cross-Site Request Forgery (CSRF)
Victim's browser submits a request the attacker forged, leveraging the user's existing session.

**Mitigation:**
- **Anti-CSRF tokens** (synchronizer token, double-submit).
- **SameSite=Lax/Strict** cookies (modern browsers default to Lax).
- **Custom request headers** (`X-Requested-With`) on JSON APIs.
- **Re-authentication** for sensitive operations.

#### D. Server-Side Request Forgery (SSRF)
App fetches a URL provided by the user → attacker pivots to internal services or cloud metadata.

**Famous case:** Capital One (2019) — SSRF to AWS IMDSv1 → temporary creds → S3 buckets.

**Mitigation:**
- **Allow-list outbound destinations**.
- **Block link-local / private** ranges (169.254.x.x, 127.0.0.0/8, 10/8, 172.16/12, 192.168/16).
- **AWS IMDSv2** (session tokens, hop-limit).
- **Network egress controls** at the host or VPC.

#### E. Broken Access Control (IDOR, missing checks)
The #1 OWASP item in 2021. Examples:
- **IDOR (Insecure Direct Object Reference)**: `/api/invoice/12345` returns *any* invoice if the server doesn't check ownership.
- **Missing function-level checks**: a user discovers `/admin/deleteUser` works when called directly.
- **Forced browsing** to undocumented endpoints.

**Mitigation:**
- **Server-side authorization on every request** (never trust the client).
- **Use opaque/unguessable identifiers** (UUIDs) — not a substitute for authorization, but reduces brute-forcing.
- **Centralized policy** (OPA, Cedar) instead of scattered `if user.isAdmin` checks.
- **Audit logs of access decisions**.

#### F. File Upload / Web Shell
Attacker uploads a `.php`, `.jsp`, `.aspx` file disguised as image → web server executes it → shell.

**Defenses:**
- **Allow-list MIME and extension** (verify magic bytes server-side).
- **Store uploads outside the web root**, serve via signed URLs.
- **Disable script execution** in upload directories (`.htaccess`, IIS handler config).
- **Anti-malware scan** uploaded files.
- **Rename files** to random IDs.
- **Limit file size** and rate.

### 3. Session Management & Cookies

- **Session ID** must be: long, random, generated server-side, regenerated after login (prevents fixation).
- **Cookie attributes** (memorize all):
  - **Secure** — HTTPS only.
  - **HttpOnly** — JS cannot read.
  - **SameSite=Strict / Lax / None** — CSRF defense.
  - **Domain / Path** — scope.
  - **Expires / Max-Age** — lifetime.
  - **Prefix `__Host-` or `__Secure-`** — browser-enforced strict rules.
- **Session timeout** — idle and absolute; force re-auth for sensitive ops.
- **Logout** must invalidate server-side, not just clear cookie.

### 4. Important Web Security Headers

| Header | Purpose |
|---|---|
| **Content-Security-Policy (CSP)** | Restrict script/style/img sources |
| **Strict-Transport-Security (HSTS)** | Force HTTPS, no downgrade |
| **X-Frame-Options / CSP frame-ancestors** | Prevent clickjacking |
| **X-Content-Type-Options: nosniff** | Stop MIME sniffing |
| **Referrer-Policy** | Control Referer leakage |
| **Permissions-Policy** | Restrict camera/mic/geo etc. |
| **Cross-Origin-Opener-Policy / Embedder-Policy / Resource-Policy (COOP/COEP/CORP)** | Spectre-class isolation |
| **Cache-Control: no-store** | For sensitive responses |

### 5. CORS — Cross-Origin Resource Sharing

Same-Origin Policy blocks cross-origin reads; CORS *selectively* loosens it via headers (`Access-Control-Allow-Origin`, `Allow-Credentials`, etc.).
- **`Allow-Origin: *`** + **`Allow-Credentials: true`** is *forbidden* by spec — common misconfig.
- Reflecting attacker `Origin` and allowing credentials = catastrophic data leak.

### 6. Clickjacking

Attacker overlays your page in an invisible iframe to trick clicks.
**Defense:** `Content-Security-Policy: frame-ancestors 'none'` (modern) or `X-Frame-Options: DENY/SAMEORIGIN` (legacy).

### 7. API Security — The OWASP API Top 10 (2023)

CySA+ now leans on this list:
1. **API1: Broken Object Level Authorization (BOLA)** — same as IDOR for APIs.
2. **API2: Broken Authentication**.
3. **API3: Broken Object Property Level Authorization** (mass-assignment).
4. **API4: Unrestricted Resource Consumption** — DoS.
5. **API5: Broken Function Level Authorization**.
6. **API6: Unrestricted Access to Sensitive Business Flows**.
7. **API7: Server-Side Request Forgery**.
8. **API8: Security Misconfiguration**.
9. **API9: Improper Inventory Management** — old/forgotten endpoints.
10. **API10: Unsafe Consumption of APIs** — third-party API trust.

API best practices: API gateway, OAuth 2.0 + JWT with short TTL, rate limiting, schema validation (OpenAPI), mTLS for B2B, comprehensive logging.

### 8. Email Authentication — SPF, DKIM, DMARC (high-yield)

| Mechanism | Layer | What it does |
|---|---|---|
| **SPF (Sender Policy Framework)** | DNS TXT | Lists authorized sending IPs |
| **DKIM (DomainKeys Identified Mail)** | DNS TXT + header signature | Cryptographic signature of message |
| **DMARC** | DNS TXT, builds on SPF + DKIM | Policy: none / quarantine / reject + reporting |

DMARC requires **alignment** — the visible `From:` domain must match the SPF/DKIM-validated domain. Without DMARC at `p=reject`, attackers can spoof your brand.

Related: **MTA-STS** (force TLS for inbound mail), **TLS-RPT**, **BIMI** (logo display when DMARC enforced).

### 9. Web Application Firewalls (WAF) and RASP

- **WAF** — inspects HTTP(S), blocks signatures (SQLi, XSS, SSRF). Modes: detection/prevention. Tuning critical.
  - Vendors: Cloudflare, AWS WAF, Imperva, F5, ModSecurity (with OWASP CRS).
- **RASP (Runtime Application Self-Protection)** — agent inside the running app.
- **Bot management** — distinguish humans, good bots, bad bots; reCAPTCHA, Cloudflare, DataDome.
- **API Gateway** for auth, rate-limit, schema enforcement.

### 10. Web-Specific Reconnaissance & Hardening

- **Robots.txt / sitemap.xml** — informative, not a security boundary.
- **Source-code comments** in HTML/JS — strip in production.
- **Error pages** — generic, never reveal stack traces.
- **Directory listing** — disable.
- **Default pages** — remove (`/admin`, `/manager`, `/phpinfo.php`).
- **Banner suppression** — remove `Server`, `X-Powered-By`.
- **TLS hardening** — TLS 1.2/1.3 only, strong ciphers, HSTS preload.
- **Subresource Integrity (SRI)** — hash CDN-loaded scripts.

### 11. Known Web Attack Tools (cross-reference Section 22)

- **Burp Suite / OWASP ZAP** — proxy + scanner.
- **sqlmap** — automatic SQLi.
- **wfuzz / ffuf / dirb / gobuster** — directory brute-force.
- **Nikto** — known web bugs.
- **XSStrike / DalFox** — XSS automation.
- **WPScan** — WordPress.
- **JoomScan, Nuclei (templated scanner)**.

### 12. Logging, Monitoring & Detection

OWASP A09 maps directly to your day job:
- Log auth attempts, access-control denials, server-side errors, admin actions.
- **W3C / Combined log format** for HTTP servers.
- Forward to SIEM; build detections for: spike in 4xx/5xx, repeated auth failure, abnormal outbound from web tier (SSRF), classic payload patterns (`<script>`, `' OR 1=1`).
- **CISA & OWASP Top 10 mapped to MITRE ATT&CK** — note T1190 (Exploit Public-Facing App), T1059 (Execution).

---

## SOC L1 Analogy

A **Splunk** correlation alert: *"100 HTTP 200 responses to /api/invoice/(\d+) from a single token in 60 seconds."*

1. You pivot to the **proxy/WAF logs**: requests are sequential `/api/invoice/100001`, `100002`, …
2. **Diagnosis: IDOR / BOLA** under OWASP A01 — the API is returning invoices regardless of ownership.
3. You correlate with the auth token's user → `user_42` only owns 3 invoices, so 97 of 100 responses leaked another customer's data.
4. **MITRE ATT&CK**: T1190 (Initial), T1213 (Data from Information Repositories).
5. Containment: WAF rule rate-limits sequential ID enumeration (compensating control); engineering hot-fixes the missing authorization check; legal evaluates breach-notification thresholds (Section 30).
6. Long term: add **CSP / HSTS / Cookie hardening** (defense-in-depth), enforce **OAuth scope checks** in API gateway, add **DAST scan** in CI.

This is a textbook Section-33 case — the technical details of the bug (A01 BOLA) plus the mitigation chain (WAF + code fix + monitoring + breach process).

---

## Mnemonics / Cheat Sheet

- **OWASP Top 10 (2021):** **"Bobby's Crypto Is Insecure, Sneaky Vince Identifies Software Logging Servers"** → **B**roken Access, **C**rypto, **I**njection, **I**nsecure Design, **S**ec Misconfig, **V**ulnerable Components, **I**dent/Auth, **S**oftware/Data Integrity, **L**ogging, **S**SRF.
- **XSS triplet:** **"Stored / Reflected / DOM"** → "**Saved, Sent, Scripted-in-browser**."
- **CSRF defense duo:** **"Token + SameSite"**.
- **Cookie attributes (essentials):** **"Secure / HttpOnly / SameSite"** → **"S-H-S"** mantra.
- **Email authentication trio:** **"SPF / DKIM / DMARC"** → "**S**ender, **K**ey-signed, **M**arching orders."
- **DMARC policy ladder:** **none → quarantine → reject**.
- **API Top 10 anchor:** **BOLA = IDOR for APIs**.
- **SSRF magic IPs to block:** **127.0.0.1 / 169.254.169.254 / RFC1918**.
- **CSP-frame-ancestors / X-Frame-Options** = clickjacking shield.
- **HSTS** = "**no HTTP downgrade ever again**."

---

## 5 Practice Questions

**Q1.** A SOC analyst reviews proxy logs and observes the following request from an authenticated user account:
`GET /api/payslip/9982 HTTP/1.1` → returns a payslip belonging to a different employee. Which OWASP Top 10 (2021) category BEST describes this finding?
A. A03 Injection
B. A07 Identification & Authentication Failures
C. A01 Broken Access Control (IDOR)
D. A02 Cryptographic Failures

**Q2.** Which combination is the MOST effective primary mitigation for SQL injection in a new application?
A. Input length limits + JavaScript form validation
B. Parameterized queries / prepared statements with bound parameters
C. A WAF with SQLi signatures only
D. Storing the database password in source code for performance

**Q3.** A security engineer wants to ensure cookies cannot be read by JavaScript and are only sent over HTTPS, while also defending against CSRF. Which set of cookie attributes BEST achieves this?
A. `Secure; HttpOnly; SameSite=Lax`
B. `Domain=*; HttpOnly`
C. `Secure; SameSite=None`
D. `HttpOnly only`

**Q4.** An organization wants attackers to be unable to spoof the company's domain in email. SPF and DKIM are configured. What is the FINAL piece needed to instruct receiving mail servers to *reject* unauthorized messages and provide reporting to the brand?
A. MX record pointing to a spam appliance
B. DMARC record with `p=reject` policy and `rua=` reporting address
C. Open relay configuration
D. TLS certificate for the mail server only

**Q5.** A product team's API endpoint `/api/internal/render?url=` accepts a URL parameter and fetches it server-side. A pen tester demonstrates that supplying `http://169.254.169.254/latest/meta-data/iam/security-credentials/` returns AWS instance credentials. Which OWASP Top 10 issue is this, and which control BEST mitigates it?
A. A03 Injection — parameterized queries
B. A10 SSRF — allow-list outbound destinations and enforce IMDSv2
C. A02 Cryptographic Failures — enable TLS 1.3
D. A09 Logging Failures — increase log verbosity

---

### Answer Key & Detailed Explanations

**Q1 — C. A01 Broken Access Control (IDOR).**
The user is authenticated but receives data for an object they don't own — the textbook IDOR pattern. Injection (A) requires payload-driven query manipulation. Auth failures (B) imply the user shouldn't be logged in at all. Crypto failures (D) deal with weak encryption.

**Q2 — B. Parameterized queries / prepared statements with bound parameters.**
This is the only structural fix that separates SQL code from data. Length limits / JS validation (A) are client-side and bypassable. WAF-only (C) is virtual patching, defense-in-depth at best. Hardcoded creds (D) is a separate critical CWE-798 finding.

**Q3 — A. `Secure; HttpOnly; SameSite=Lax`.**
- Secure → HTTPS only
- HttpOnly → blocks JS access
- SameSite=Lax → CSRF protection while allowing top-level navigation
(B) lacks `Secure` and `SameSite`. (C) `SameSite=None` *requires* Secure but provides no CSRF protection on its own. (D) lacks Secure and SameSite.

**Q4 — B. DMARC record with `p=reject` policy and `rua=` reporting address.**
DMARC consumes SPF+DKIM results, enforces alignment, and tells receivers to reject (or quarantine) failures while emitting aggregate reports to `rua=`. MX (A), open relay (C), and only TLS (D) don't address spoofing of the domain.

**Q5 — B. A10 SSRF — allow-list outbound destinations and enforce IMDSv2.**
The classic Capital One pattern. SSRF lets the server make requests on behalf of the attacker; the AWS link-local metadata endpoint must be blocked, and IMDSv2 (session-token + hop-limit) defeats the typical SSRF abuse. Other answers don't match the described attack.

---

> **Section 33 takeaway for the exam:** Memorize the **OWASP 2021 Top 10 in order**, recognize **IDOR/BOLA** as the #1 web bug, lock in the **Secure/HttpOnly/SameSite** cookie trio, the **SPF/DKIM/DMARC** email trio, the **CSP/HSTS/X-Frame-Options** header trio, and the **SSRF + IMDSv2** combo. When a question describes a web attack, decide *which OWASP letter* it maps to first — the right answer almost always falls out of that mapping.
