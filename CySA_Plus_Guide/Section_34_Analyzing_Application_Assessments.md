# Section 34: Analyzing Application Assessments

---

## Core Concept

Application assessments evaluate the security posture of software through various testing methodologies. This section teaches you how to interpret results from SAST, DAST, IAST, penetration tests, and code reviews — determining what's critical, what's noise, and what to fix first.

---

## Detailed Breakdown

### 1. Types of Application Security Testing

| Test Type | Approach | When | What It Finds |
|-----------|----------|------|---------------|
| **SAST (Static)** | Analyzes source/bytecode without executing | Development | Code-level flaws, hardcoded creds, buffer overflows |
| **DAST (Dynamic)** | Tests running application from outside | Staging/Production | XSS, SQLi, misconfigs (black-box) |
| **IAST (Interactive)** | Agent inside app observes during testing | Testing | Combines SAST+DAST accuracy |
| **SCA (Software Composition Analysis)** | Scans dependencies/libraries | Build pipeline | Known CVEs in third-party libraries |
| **Manual Code Review** | Human expert reviews source code | Development | Logic flaws, business logic bugs |
| **Penetration Testing** | Skilled tester attempts real exploitation | Pre-release/Annual | Exploitability validation |
| **Fuzzing** | Random/malformed input to find crashes | Testing | Memory corruption, unexpected behaviors |

---

### 2. SAST (Static Application Security Testing)

**How it works:** Scans source code, bytecode, or binary without running the application.

**Strengths:**
- Finds vulnerabilities early (shift left)
- Identifies exact line of code with the flaw
- Covers all code paths (even untested ones)
- Fast and scalable

**Weaknesses:**
- High false positive rate
- Cannot find runtime/configuration issues
- Language-specific (need different tools per language)
- Cannot find authentication/authorization flaws
- May miss vulnerabilities in third-party libraries (binaries)

**Common SAST Tools:** SonarQube, Checkmarx, Fortify, Veracode, Semgrep

**Common SAST Findings:**
- SQL injection (string concatenation in queries)
- Hardcoded credentials
- Buffer overflows (unsafe functions)
- Null pointer dereferences
- Insecure cryptographic algorithms
- Race conditions
- Resource leaks

---

### 3. DAST (Dynamic Application Security Testing)

**How it works:** Sends malicious inputs to a running application and observes responses (like an automated penetration test).

**Strengths:**
- Finds real exploitable vulnerabilities
- Language/framework agnostic
- Finds configuration issues
- Low false positive rate (if it triggers, it's probably real)

**Weaknesses:**
- Only tests reachable code paths
- Cannot identify source code location of flaw
- Slower than SAST
- Requires running application
- Can only find vulnerabilities it has test cases for

**Common DAST Tools:** OWASP ZAP, Burp Suite, Nikto, Acunetix, HCL AppScan

---

### 4. IAST (Interactive Application Security Testing)

**How it works:** Instruments the application with an agent that observes code execution during normal testing/usage.

**Strengths:**
- Lower false positives than SAST
- Identifies exact code location (like SAST)
- Tests in realistic runtime context (like DAST)
- Works during normal QA testing

**Weaknesses:**
- Requires agent deployment
- Language/framework specific
- Only covers exercised code paths
- Performance overhead

---

### 5. SCA (Software Composition Analysis)

**What it does:** Identifies all third-party libraries/dependencies and checks them against vulnerability databases.

**Why it matters:** 80-90% of modern application code comes from open-source libraries. One vulnerable dependency = your app is vulnerable.

**What SCA reports:**
- Library name and version
- Known CVEs affecting that version
- CVSS scores
- License compliance issues
- Available patched version
- Transitive dependencies (dependencies of dependencies)

**Common SCA Tools:** Snyk, Dependabot, OWASP Dependency-Check, WhiteSource, Black Duck

---

### 6. Interpreting Assessment Results

#### Severity vs. Exploitability Matrix:

| SAST Finding | Severity | Exploitable? | Priority |
|-------------|----------|--------------|----------|
| SQL injection (parameterizable) | Critical | If reachable from user input — YES | P1 |
| Hardcoded API key in test file | High | If test file deployed — maybe | P3 |
| Missing null check | Medium | Usually DoS only | P4 |
| Deprecated function usage | Low | Not directly exploitable | P5 |

#### False Positive Indicators in SAST:
- Code path is unreachable (dead code)
- Input is already validated upstream
- Framework provides built-in protection
- Test/mock code (not production)
- Generated code (auto-generated)

#### Validating DAST Findings:
- Check if WAF blocked the attempt vs. the app was actually vulnerable
- Verify the response indicates successful exploitation (data leak, error, behavior change)
- Cross-reference with source code to confirm vulnerability
- Re-test manually to confirm automated finding

---

### 7. Penetration Test Reports

**Key sections of a pentest report:**

| Section | Content |
|---------|---------|
| **Executive Summary** | Business-language overview for management |
| **Scope** | What was tested, boundaries, rules of engagement |
| **Methodology** | Tools and techniques used |
| **Findings** | Each vulnerability with evidence and severity |
| **Risk Rating** | CVSS scores, business impact |
| **Proof of Concept** | Evidence of exploitation (screenshots, data) |
| **Recommendations** | Specific remediation steps |
| **Positive Findings** | What was done RIGHT (passed tests) |

**Interpreting Pentest Severity:**

| Level | Meaning |
|-------|---------|
| **Critical** | Full system compromise, data breach possible NOW |
| **High** | Significant access gained, serious data exposure |
| **Medium** | Limited access or information disclosure |
| **Low** | Minor information leak, theoretical risk |
| **Informational** | Best practice recommendation, not a vulnerability |

---

### 8. Code Review Process

**Manual code review focuses on:**
- Business logic flaws (automated tools can't find these)
- Authentication/authorization bypass
- Race conditions
- Cryptographic misuse
- Data flow from input to output (taint analysis)
- Error handling and information leakage
- Privilege management

**Review Checklist:**
1. All inputs validated?
2. All outputs encoded?
3. Authentication on every sensitive function?
4. Authorization checked (not just authentication)?
5. Secrets externalized (not hardcoded)?
6. Error messages generic (no stack traces)?
7. Cryptography using approved algorithms?
8. Logging sufficient for security monitoring?

---

### 9. Metrics and Reporting

| Metric | What It Measures |
|--------|-----------------|
| **Vulnerability Density** | Findings per KLOC (thousand lines of code) |
| **Fix Rate** | Percentage of findings resolved per sprint |
| **Mean Time to Remediate** | Average days from finding to fix |
| **Reintroduction Rate** | Same vulnerability types coming back |
| **SAST False Positive Rate** | Percentage of findings that are invalid |
| **Coverage** | Percentage of codebase scanned |
| **Risk Score Trend** | Overall security posture over time |

---

### 10. Integrating Security into CI/CD

```
Code Commit -> SAST Scan -> Build -> SCA Check -> DAST Scan -> Deploy
     |              |          |           |            |          |
     |        [Block if      |    [Block if       [Alert on    |
     |         Critical]      |     Critical CVE]   findings]   |
     |                        |                                  |
     └── Code Review ─────────┘                    Pen Test (periodic)
```

**"Shift Left"** = Move security testing earlier in the development process (cheaper and faster to fix).

---

## SOC L1 Analogy

**Scenario:** Development team shares their quarterly SAST report with the security team. 847 findings.

Your analysis:
1. **Filter by severity:** 12 Critical, 45 High, 200 Medium, 590 Low
2. **Focus on Critical:** 8 SQL injections, 3 hardcoded credentials, 1 command injection
3. **Validate:** Are these in production code or test code? Reachable by users?
4. **Cross-reference with DAST:** Did the DAST scan also find these? (If SAST+DAST agree = high confidence)
5. **Check SCA results:** Any critical CVEs in dependencies deployed to production?
6. **Report:** "12 critical findings in production code, 8 SQLi need immediate parameterization, 3 secrets need rotation and vault migration"

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| Testing types | "SAST=Source, DAST=Deployed, IAST=Instrumented, SCA=Supply" |
| SAST weakness | "SAST can't see the running world — finds potential, not proof" |
| DAST weakness | "DAST can't see the code — finds symptoms, not root cause" |
| SCA importance | "80% of your code isn't yours — scan your dependencies" |
| Shift Left | "Find it early = fix it cheap" |
| False positive triage | "Unreachable? Already validated? Test code? = False positive" |
| Pentest report priority | "Proof of concept = real risk; Informational = nice to know" |
| CI/CD security | "Every commit = security gate" |

---

## 5 Practice Questions

### Question 1
A SAST tool reports a SQL injection vulnerability in a function. Upon review, the code path to that function requires authentication AND the input is validated by an upstream middleware. What should the analyst conclude?

A) The finding is Critical and requires immediate remediation  
B) The finding is likely a false positive due to input validation, but should be documented  
C) SAST findings are always accurate and should never be questioned  
D) The function should be deleted from the codebase

### Question 2
Which application testing method identifies vulnerabilities in third-party libraries and open-source dependencies?

A) SAST  
B) DAST  
C) SCA (Software Composition Analysis)  
D) Manual Penetration Testing

### Question 3
A DAST scan reports a reflected XSS vulnerability with proof that the injected script was executed in the response. A SAST scan on the same codebase did NOT detect this. Why might SAST have missed it?

A) SAST only finds buffer overflows  
B) The vulnerability is in a dynamically generated code path that SAST couldn't trace, or in framework-level output rendering  
C) SAST tools cannot detect any injection vulnerabilities  
D) DAST results are always false positives

### Question 4
An organization wants to automate security testing in their CI/CD pipeline to catch critical vulnerabilities before code reaches production. Which combination provides the BEST coverage?

A) Manual code review only  
B) SAST in the build stage + SCA for dependency checks + DAST in staging  
C) Annual penetration test only  
D) DAST in production only

### Question 5
A penetration test report shows a "Critical" finding with proof-of-concept that demonstrates data exfiltration from the production database. Management asks for timeline. What is the appropriate response?

A) Schedule remediation for the next quarterly patch cycle  
B) Immediate remediation — critical finding with proven exploitation path should be fixed within hours to days  
C) Add to the backlog for the next sprint  
D) Request a second penetration test to confirm

---

## Answer Key

**Q1: B)** Upstream validation makes exploitation unlikely — probable false positive. Document for defense-in-depth but don't treat as emergency.

**Q2: C)** SCA specifically scans third-party dependencies against vulnerability databases (Snyk, Dependabot, OWASP Dependency-Check).

**Q3: B)** SAST may miss vulnerabilities in dynamic code paths, template engines, or framework-level rendering that only manifest at runtime.

**Q4: B)** Layered approach: SAST catches code flaws early, SCA catches vulnerable dependencies, DAST validates in running application.

**Q5: B)** Critical finding with proven exploitation = immediate action. Data exfiltration PoC means the path to breach exists NOW.
