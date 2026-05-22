# Section 34: Analyzing Application Assessments

## Section Title & Core Concept

**Core Concept:** An *application assessment* is the structured testing of a piece of software for security weaknesses. The CySA+ exam expects you to recognize the **categories of testing** (SAST, DAST, IAST, SCA, fuzzing, manual pen test, code review), to know **what each tool detects and misses**, to **read their output**, and to make **defensible recommendations** based on findings. This section is the "lab report reading" complement to Section 32 (the bugs themselves).

---

## Detailed Breakdown

### 1. Family Tree of Application Testing Methods

| Acronym | Full Name | When it runs | What it sees | Strengths | Blind Spots |
|---|---|---|---|---|---|
| **SAST** | Static Application Security Testing | At build / on PR | Source or binary | Early, line-level results, no app to run | Lots of false positives; can't see runtime |
| **DAST** | Dynamic Application Security Testing | Against running app | HTTP / API surface | Real attacker view, no source needed | Misses dead code; auth/state coverage gaps |
| **IAST** | Interactive Application Security Testing | Inside running app via agent | Code + runtime | Lower FP, deep coverage | Requires agent in dev/test |
| **RASP** | Runtime Application Self-Protection | In production | Real attacks | Blocks live exploitation | Performance overhead; not "test" in classical sense |
| **SCA** | Software Composition Analysis | Build time | Dependencies (SBOM) | Catches CVEs in libs (e.g., Log4Shell) | Doesn't analyze first-party code |
| **Fuzzing** | Random/Generation/Coverage-guided | Build / nightly | Parsers / file formats | Finds memory & logic edge cases | Slow; needs harness |
| **Pen Test** | Human red-team | Pre-prod / annual | Whole stack | Logic flaws, chained exploits | Expensive, point-in-time |
| **Manual Code Review** | Human eyes | Pre-merge | Source | Logic & business-context bugs | Doesn't scale |

Mature teams combine SCA + SAST + DAST + IAST in CI/CD; fuzzing for risky parsers; pen test annually; bug bounty continuously.

### 2. Static Analysis (SAST) — Reading the Code Without Running It

**How it works:** parses source/IR, builds a control-flow + data-flow graph, applies rules and taint analysis ("does user input reach a dangerous sink?").

**Tools:**
- Open source: **Semgrep**, **CodeQL**, **Bandit (Python)**, **Brakeman (Rails)**, **gosec**, **SpotBugs/Find Security Bugs (Java)**.
- Commercial: **Checkmarx**, **Fortify SCA**, **Veracode**, **Coverity**, **SonarQube** (with security plugins).

**What SAST is good at:**
- Buffer overflows in C/C++, format strings, missing bound checks.
- Injection sinks in Java/.NET/JS where input flows to `Statement.execute(...)`.
- Hardcoded secrets, weak crypto APIs, insecure deserialization patterns.
- Insecure config in code (cookie flags, TLS settings).

**What SAST struggles with:**
- Reflection / dynamic dispatch (Java reflection, JS `eval`, Python `getattr`).
- Authentication / authorization logic (semantic, not syntactic).
- Race conditions and concurrency.
- Bugs in third-party binary libraries.

**Reading SAST output:**
- **Severity** (Critical/High/Medium/Low/Info) + **Confidence** (High/Medium/Low).
- **Vulnerability type** mapped to **CWE** (e.g., CWE-89 SQLi).
- **Source / Sink** with line numbers and the *taint path* (data flow).
- **Triage states:** True positive / False positive / Mitigated / Risk-accepted / Won't fix.

> **Exam phrase:** "scanned without executing" or "during the build pipeline" → **SAST**.

### 3. Dynamic Analysis (DAST) — Attacking the Running App

**How it works:** spider/crawl the app, fire payloads, observe responses, sometimes use authenticated sessions.

**Tools:**
- Free: **OWASP ZAP**, **Nikto**, **wapiti**, **Nuclei** (template-based).
- Commercial: **Burp Suite Pro / Enterprise**, **Acunetix**, **Invicti (Netsparker)**, **AppScan**.

**What DAST is good at:**
- XSS, SQLi, command injection at the HTTP boundary.
- Misconfigurations (missing security headers, default pages, directory listing).
- Auth flaw symptoms (session fixation, password reset abuse).
- TLS / cert weaknesses.

**Limitations:**
- Misses code paths it can't reach (admin features, complex multi-step workflows).
- Can break the app (writes test data; corrupt forms).
- High FP on logic flaws; low coverage of API endpoints unless given an OpenAPI spec.

**Reading DAST output:**
- HTTP request/response evidence with payload highlighted.
- Confidence rating; many DAST tools mark "Confirmed" when an oracle (time-based SQLi, error pattern) succeeded.
- CVSS suggestion + CWE mapping.
- **Always** verify before opening tickets — DAST FP rate is real.

### 4. IAST and RASP

- **IAST** = SAST-DAST hybrid: an agent in the running app reports as DAST/test traffic exercises code paths. Produces *both* the HTTP request *and* the exact source line.
- **RASP** = production agent that *blocks* attacks at runtime by hooking dangerous functions.
- Vendors: **Contrast Security**, **HCL AppScan IAST**, **Sysdig**, **Imperva RASP**.
- Best for orgs with heavy CI/CD that want low FP and deep coverage.

### 5. SCA & SBOM in Practice

- **SCA tools** ingest your manifest (`package.json`, `pom.xml`, `requirements.txt`, `go.mod`) and produce a CVE list.
- **Output rows** typically include: package name, version, transitive path, CVE ID, CVSS, fixed-in version, license.
- **Common pitfalls:**
  - Reachability — many CVEs in libs aren't actually called.
  - License risk (GPL contamination) is a separate compliance concern.
  - Dev-only dependencies have lower runtime risk.
- Pair with **SBOM (SPDX/CycloneDX)** for downstream consumers.

### 6. Fuzzing — Find What Tests Don't Cover

- **Mutation-based** (AFL++, libFuzzer) — modify valid samples.
- **Generation-based** (Peach, BooFuzz) — build inputs from grammar/spec.
- **Coverage-guided** — uses code coverage to evolve inputs (today's standard).
- **In-process / harness fuzzing** is fastest.
- **OSS-Fuzz** — Google service that runs continuous fuzzing on OSS projects.
- Best for parsers, codecs, file formats, ASN.1, regex engines, network protocols.
- Findings often include the crashing input + stack trace; pair with **AddressSanitizer** to spot memory bugs.

### 7. Manual Code Review — The Logic Layer

Tools find syntactic bugs; humans find **logic bugs**:
- "User can buy with negative quantity → refunds money."
- "Password reset token never expires."
- "Race in promo-code redemption."
- "Integer ID enumeration leaking customer count."

Guidelines:
- **OWASP Code Review Guide** for methodology.
- Use checklists (auth, authz, input validation, output encoding, crypto, error handling, logging).
- Diff-driven reviews on every PR; full audit before major releases or security-sensitive merges.

### 8. Penetration Testing Scoping & Reporting

CySA+ wants you to know test types:

- **Black-box** — no internal info.
- **Gray-box** — partial info / a low-priv account.
- **White-box / crystal-box** — full access including source.
- **Internal** vs **External** scope.
- **Red team** — adversary emulation, stealthy, full-stack including people/process.
- **Purple team** — red + blue working together to improve detections.
- **Bug Bounty** — crowd-sourced, ongoing.

#### Pen Test Phases (Penetration Testing Execution Standard / NIST 800-115)
1. **Pre-engagement** — RoE, scope, authorization letter.
2. **Reconnaissance** — passive then active.
3. **Vulnerability Identification**.
4. **Exploitation**.
5. **Post-Exploitation / Lateral Movement**.
6. **Reporting** with prioritized findings + remediation guidance.
7. **Retest**.

A pen test report typically includes Executive Summary, Methodology, Findings (each with CVSS + CWE + steps to reproduce + business impact), Remediation Recommendations, Appendix with raw output.

### 9. Reading & Triaging Findings — A Practical Framework

For each finding, ask:

1. **Asset Context** — which service? customer-facing? regulated? PCI-CDE?
2. **Reproducibility** — is the PoC reliable?
3. **Pre-conditions** — auth required? specific user role?
4. **Impact** — confidentiality / integrity / availability — and *business* effect (revenue, brand, legal).
5. **Exploitability today** — public exploit? KEV?
6. **Fix complexity** — code change, config change, vendor patch?
7. **Compensating controls in place** — WAF rule, network ACL, MFA?

Map all that into your **risk register / remediation SLA** matrix (Section 25).

### 10. Common Findings & What They Imply

| Finding | Likely Tool | Implication |
|---|---|---|
| `SQLi at /search?q=` confirmed via time-based blind | DAST/Burp | OWASP A03; high impact; immediate remediation |
| `NULL pointer dereference at parser.cpp:241` | Fuzzing/SAST | Memory bug, possible DoS or RCE; prioritize |
| `Hardcoded credential 'aws_secret_access_key'` | SAST/secret scan | CWE-798; rotate creds + remove from history |
| `log4j-core 2.14 with CVE-2021-44228` | SCA | KEV; emergency patch + WAF |
| `Anti-CSRF token missing on /transfer` | DAST/manual | OWASP A01-adjacent (or A07); add tokens |
| `Verbose error reveals stack trace` | DAST | Information disclosure; suppress |
| `Cookie missing HttpOnly/Secure` | DAST | Session theft risk; enable flags |
| `403 bypass via path traversal /admin/..%2f` | Manual / Burp | Broken access control; server-side fix |
| `Out-of-bounds read in image decoder` | Fuzzing + ASan | Memory bug; patch + DEP/ASLR |

### 11. Reporting Quality Matters

- **Reproducibility steps** ("1. Login as user X, 2. POST to /api…").
- **Evidence**: screenshots, raw HTTP, line-anchored code snippet.
- **CVSS vector + CWE ID + OWASP category**.
- **Recommendation tied to existing patterns** (use the framework's parameterized API, escape with X library).
- **Track to closure** with retest evidence; never just trust the developer's assertion.

### 12. Metrics for an Application Security Program

- **Mean Time to Remediate (MTTR)** by severity.
- **% of findings closed within SLA**.
- **Defect density per KLOC**.
- **% of repos with SAST/SCA enabled**.
- **% of pipelines with secret scanning**.
- **Coverage of OWASP ASVS Level X** for given apps.

---

## SOC L1 Analogy

A pre-prod release is being held while two findings come in:

1. **SAST** flags `CWE-89 SQL Injection` at `OrderService.java:213` — taint path from HTTP `id` param into `Statement.executeQuery`.
2. **DAST** confirms a time-based blind SQLi at `/orders?id=1' AND SLEEP(5)--`.
3. You correlate the two: **same vulnerability, two evidence sources**. High confidence true positive.
4. **MITRE ATT&CK**: T1190 (Initial Access) → T1078 / T1021 (lateral via DB).
5. **Recommendation:** convert to `PreparedStatement` with bound parameters; add WAF rule as compensating control during deploy; add unit test that fails on raw concatenation.
6. **Verification:** re-run DAST after fix to confirm closure.
7. **Splunk** detection enrichment: add a rule that alerts on common SQLi tokens in `/orders` requests post-deployment to catch attempted exploitation in case of regression.

This is the daily work of an L1 in an AppSec-aware SOC: receive the assessment output, validate, prioritize, recommend fix, monitor.

---

## Mnemonics / Cheat Sheet

- **Big four assessment families:** **"S-D-I-S"** → **S**AST, **D**AST, **I**AST, **S**CA. Add **F** for Fuzzing → **"SDISF"**.
- **SAST = Source code, no run; DAST = Dynamic, runtime, no source.**
- **IAST = Inside Agent + Static-flavored**.
- **SCA = Supply Chain (libraries)**.
- **Pen test color spectrum:** **"Black / Gray / White / Crystal"** — info disclosed grows.
- **Pen test phases:** **"P-R-V-E-P-R-R"** → Pre-engagement, Recon, Vuln-ID, Exploit, Post-exploit, Report, Retest.
- **Tool mnemonic for SAST:** **"Semgrep, Sonar, Checkmarx, Fortify, Veracode"** → "5 S/C/F/V."
- **Tool mnemonic for DAST:** **"ZAP, Burp, Nikto, Nuclei, Acunetix"**.
- **Reachability ≠ Severity:** A high-CVSS lib bug may be low-risk if not invoked.
- **Always retest after fix** — a finding isn't closed until evidence shows it's gone.

---

## 5 Practice Questions

**Q1.** A development team integrates a tool into their CI pipeline that examines source code on every pull request, identifies taint flows from HTTP parameters into SQL execution, and reports CWE IDs with file/line numbers. Which testing method is BEST described?
A. DAST
B. SAST
C. SCA
D. RASP

**Q2.** A SOC analyst is reviewing an SCA report. The report shows `lodash 4.17.15` flagged for a high-severity prototype-pollution CVE. The application's code never invokes the vulnerable function (verified via reachability analysis). Which is the MOST defensible immediate triage?
A. Mark as critical and patch within 24 hours regardless of context
B. Risk-accept indefinitely without further review
C. Document the reachability analysis, plan an upgrade in the next sprint, and add a rule to detect future use of the vulnerable API
D. Remove SCA from the pipeline because of the false-positive rate

**Q3.** Which assessment method is BEST suited to discover edge-case crashes in a media-file parser written in C++?
A. Code review only
B. Coverage-guided fuzzing with sanitizers (e.g., libFuzzer + ASan)
C. Web vulnerability scanner
D. Black-box pen test of the web UI

**Q4.** During a black-box external pen test, the tester has no credentials, only the public URL. Which test type and approach apply?
A. Gray-box, with read-only DB access
B. Black-box, external, simulating an unauthenticated attacker
C. White-box, with full source code
D. Internal red team with domain admin

**Q5.** Reviewing application assessment results, an analyst sees a finding flagged by SAST as "High confidence — taint path source: HTTP 'name' → sink: `runtime.exec(...)`." Which CWE category is MOST likely, and which fix is BEST?
A. CWE-79 XSS — add output encoding
B. CWE-78 OS Command Injection — never pass user data into shell; use array-form `ProcessBuilder` with explicit arguments and no shell interpolation
C. CWE-352 CSRF — add anti-CSRF tokens
D. CWE-918 SSRF — restrict outbound URLs

---

### Answer Key & Detailed Explanations

**Q1 — B. SAST.**
Source code analysis at build/PR time with taint tracking and CWE/line-number output is the textbook SAST profile. DAST (A) requires a running app. SCA (C) targets dependencies, not first-party code. RASP (D) runs in production protecting the live app.

**Q2 — C. Document the reachability analysis, plan an upgrade in the next sprint, and add a rule to detect future use of the vulnerable API.**
Mature programs combine raw CVSS with reachability and exposure to set realistic SLAs. (A) treats every CVE as critical regardless of context, wasting cycles. (B) risk-accepting indefinitely without controls is poor governance. (D) removing SCA worsens posture.

**Q3 — B. Coverage-guided fuzzing with sanitizers (e.g., libFuzzer + ASan).**
Fuzzing excels at parser edge cases; combining with ASan catches memory bugs that would otherwise silently corrupt. Code review (A) finds logic bugs but rarely random-input crashes. Web scanners (C) and black-box web pen tests (D) don't reach the C++ parser API surface effectively.

**Q4 — B. Black-box, external, simulating an unauthenticated attacker.**
Black-box = zero info; external = perimeter; unauthenticated = no creds. (A), (C), (D) all involve elevated information or internal positioning.

**Q5 — B. CWE-78 OS Command Injection.**
The sink `runtime.exec(...)` (or `Runtime.getRuntime().exec` / `os.system` / `subprocess.run(shell=True)`) executing untrusted input is OS Command Injection. The proper fix is to avoid shell interpolation entirely — pass the program and its arguments as a list/array (`ProcessBuilder("cmd", arg1, arg2)`), never as a concatenated string.

---

> **Section 34 takeaway for the exam:** Identify the **tool family** by what it sees and when it runs (SAST/DAST/IAST/SCA/Fuzzing/Manual). Tie each finding to its **CWE / OWASP** category. Reachability + business context drive prioritization, not raw CVSS. **Always retest** before closing. The right answer to "which test do I run?" depends on what artifact you have (source vs running app vs dependency manifest vs binary parser).
