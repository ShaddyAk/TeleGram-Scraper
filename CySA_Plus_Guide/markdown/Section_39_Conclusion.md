# Section 39: Conclusion — The CySA+ Master Cheat Sheet & Exam-Day Strategy

## Section Title & Core Concept

**Core Concept:** This final section is your **exam-day battlefield map**. We compress the entire 18-section journey into the high-yield facts, distill the test-taking strategy CompTIA actually rewards, and give you a study schedule for the **last 7 days before the exam**. The goal: walk in knowing *exactly* how the questions are written, where the trap answers hide, and how to get the score you need (passing scale ≈ 750/900) without burning out.

---

## Detailed Breakdown

### 1. CySA+ (CS0-003) Exam At-a-Glance

| Item | Value |
|---|---|
| **Exam Code** | CS0-003 (current; CS0-002 retired) |
| **Number of questions** | Maximum 85 |
| **Time** | 165 minutes |
| **Format** | Multiple choice + Performance-Based Questions (PBQs) |
| **Passing Score** | 750 / 900 |
| **Validity** | 3 years (renewable via CE program) |
| **Recommended Experience** | 4+ years in IT/security (Network+/Security+ as a base) |
| **Prerequisites** | None mandatory; Security+ strongly recommended |

#### Four Domains (with weights)
1. **Security Operations** — 33%
2. **Vulnerability Management** — 30%
3. **Incident Response and Management** — 20%
4. **Reporting and Communication** — 17%

> Note: this 21–39 sections package focuses heavily on Domains 2–4 (vulnerability mgmt, governance, frameworks, IR-supporting topics). Domains 1 and aspects of 3 are covered in the earlier (1–20) sections of your overall course.

### 2. The Five Most-Tested "Buckets" — final hot list

Use these as your *if-in-doubt-pick-this* references.

#### Bucket A: Frameworks and Acronyms
- **NIST CSF Functions** (Govern, Identify, Protect, Detect, Respond, Recover).
- **NIST RMF 7 steps** (Prepare → Categorize → Select → Implement → Assess → Authorize → Monitor).
- **ISO 27001 / 27002**, **CIS Controls v8**, **MITRE ATT&CK** (14 enterprise tactics), **Cyber Kill Chain (7 stages)**, **Diamond Model**, **STRIDE**.
- **PCI DSS** quarterly external scans by **ASV**, **GDPR 72-hour breach notification, 4% global turnover fines**, **HIPAA 60-day breach + BAA**.

#### Bucket B: Vulnerability Management
- **Lifecycle**: Identify → Analyze → Prioritize → Remediate → Verify → Report.
- **CVSS v3.1 vector decoding** (`AV/AC/PR/UI/S/C/I/A`).
- **Severity bands**: 0 / 0.1–3.9 / 4–6.9 / 7–8.9 / 9–10.
- **CISA KEV** + **EPSS** override raw CVSS.
- **SCAP family**: CVE / CWE / CCE / CPE / CVSS / OVAL / XCCDF.
- **Credentialed scan = most accurate**, **passive scan = safe for OT**.

#### Bucket C: Identity, Network, Cloud
- **AAA**, **5 auth factors**, **MFA combinations**.
- **DAC / MAC / RBAC / ABAC / RuBAC** in order of restrictiveness (MAC > RBAC > DAC).
- **Kerberos flow** + port **88**, **LDAP 389/636**, **RADIUS 1812 / TACACS+ 49**.
- **SAML / OAuth 2.0 / OIDC / mTLS / JWT**.
- **Pass-the-Hash**, **Kerberoasting**, **Golden / Silver Ticket**.
- **DMZ / iDMZ / Jump host / Microsegmentation / Honeypot**.
- **Cloud service models** (IaaS/PaaS/SaaS/FaaS) + **Shared Responsibility**.
- **Cloud security tools alphabet** (CSPM, CWPP, CIEM, CNAPP, DSPM, CASB, SSPM).

#### Bucket D: Software, Web, and Application Security
- **OWASP Top 10 (2021)** memorized.
- **OWASP API Top 10** essentials (BOLA = #1).
- **CWE Top 25 highlights**: 79, 89, 787, 416, 22, 352, 502, 434, 798, 918.
- **Compiler/OS exploit mitigations**: DEP / ASLR / CFI / Stack canaries.
- **SAST / DAST / IAST / SCA / Fuzz / Pen test** — what each finds.
- **Cookie attributes** (Secure / HttpOnly / SameSite).
- **Email auth**: SPF / DKIM / DMARC.
- **JWT pitfalls**: `alg:none`, HS/RS confusion, missing `aud`.
- **TLS 1.2/1.3 only**, **AES-GCM**, **Argon2/bcrypt**, **CRL/OCSP**.

#### Bucket E: Data, Privacy, Automation
- **Classification** & **role hierarchy** (Owner / Steward / Custodian / Subject) + **Controller / Processor**.
- **NIST 800-88 stages** (Clear / Purge / Destroy).
- **Tokenization vs Encryption vs Hashing** distinctions.
- **Privacy by Design** principles, **DPIA** requirement.
- **SOAR** = Orchestration + Automation + Response.
- **STIX / TAXII / MISP / Sigma / YARA**.
- **CI/CD security gates** + **IaC scanning**.

### 3. Question Patterns CompTIA Loves

CompTIA's CySA+ items follow predictable structures. Recognize these and you save minutes per question.

#### Pattern 1: "Best" or "Most" — pick the *primary* control
> *"Which is the BEST mitigation for SQL injection?"* → Parameterized queries (the structural fix), **not** WAF (compensating).

#### Pattern 2: "First" — pick the immediate next step
> *"After detecting confirmed malware on a workstation, what is the FIRST action?"* → Containment (isolate), not eradication.

#### Pattern 3: Scenario with a constraint
The constraint determines the answer. Typical constraints:
- "Cannot patch right now" → compensating control.
- "Without sending packets" → passive (OSINT).
- "Most accurate / fewest false positives" → credentialed scan.
- "Cannot crash the device" → passive monitoring.
- "Public-facing" → external scan + WAF.
- "PCI scope reduction" → tokenization + segmentation.

#### Pattern 4: Acronym soup
Make sure you know acronyms cold — the question often *defines* one acronym in the stem and asks you to identify the matching tool. Don't second-guess; pick the term that matches the definition exactly.

#### Pattern 5: PBQs (Performance-Based Questions)
- Drag-and-drop matching (e.g., match log entry to attack type).
- Simulated terminal interactions (ping, nmap, grep).
- Tabular gap-fill (configure firewall rules, classify findings).

**PBQ strategy:** *Skip them first if they're slow*; mark for review and circle back. Spend at most ~5 minutes per PBQ on first pass.

### 4. The "Eliminate Two" Technique (your best friend)

For most multi-choice questions:
1. **Read the question stem** before peeking at options.
2. **Cross out two clearly wrong** answers — usually the ones unrelated to the scenario or technically wrong.
3. **Compare the remaining two** based on the scenario's *constraint*.
4. Choose the most *modern, secure, and scenario-fitting* option.

### 5. Words That Are Almost Always Wrong

If an answer contains these phrases, it's usually wrong (unless the question explicitly asks for the worst practice):

- "Disable encryption to improve performance"
- "Use the same password across systems"
- "Hardcode credentials in source"
- "Store secrets in a public Git repo"
- "Trust user input"
- "Allow `*` for all origins with credentials"
- "Use SSLv3 / TLS 1.0 / RC4 / MD5 / SHA-1 for security"
- "Disable monitoring to save resources"
- "Skip change management for emergency"
- "Email credentials to users"
- "Run all services as root/Domain Admin"

### 6. Words That Are Usually Right

- "Apply principle of least privilege"
- "Use parameterized queries"
- "Enable MFA"
- "Encrypt data at rest, in transit, in use"
- "Segment the network"
- "Document and follow change management"
- "Use compensating controls when patching is not feasible"
- "Use credentialed scans for accuracy"
- "Validate via re-scan"
- "Use signed and scanned container images"
- "Prefer modern, AEAD ciphers (AES-GCM)"
- "Apply defense-in-depth"

### 7. Time Management — the 165-minute plan

| Pass | Goal | Time |
|---|---|---|
| **Pass 1** | Answer everything you know in <60 sec each. Skip PBQs. Mark anything > 90s. | ~75 min |
| **Pass 2** | Tackle PBQs one at a time. | ~60 min |
| **Pass 3** | Review marked questions. Use elimination + scenario constraint. | ~25 min |
| **Buffer** | Final breath, double-check submission. | ~5 min |

Never leave a question blank — partial-credit math says guessing is always better than empty.

### 8. Last-Week Study Plan (7 days)

| Day | Focus | Deliverable |
|---|---|---|
| **Day 1** | Sections 21–23 review (frameworks, enumeration, vuln scanning) | Quiz yourself with section practice questions |
| **Day 2** | Sections 24–26 (scanner output, mitigation, IAM) | Build a CVSS decoding flashcard set |
| **Day 3** | Sections 27–29 (network arch, hardware, specialized tech) | Diagram the Purdue Model + DMZ from memory |
| **Day 4** | Sections 30–32 (privacy, crypto, software vulns) | Re-derive AAA, GDPR principles, OWASP Top 10 |
| **Day 5** | Sections 33–35 (web, app assessments, cloud) | Decode 10 CVSS strings; rewrite SAST vs DAST in your own words |
| **Day 6** | Sections 36–38 (SOA, cloud assessments, automation) | Walk through a SOAR phishing playbook, end to end |
| **Day 7** | Cumulative + rest | One full timed practice test in the morning, light review evening, lights-out by 22:00 |

### 9. Day-Of Checklist

- **Sleep**: 7–8 hours minimum.
- **Eat**: light breakfast, hydrate.
- **Arrive**: 30 min early (testing center) or 15 min before scheduled online launch.
- **ID**: Two valid IDs, primary photo + signature.
- **Whiteboard / scratch**: Set up your notes — write the key tables (CVSS bands, OWASP Top 10, port numbers, RFC1918 ranges) the moment the timer starts and you have scratch access.
- **Breathing**: between questions, 1 deep breath if you start panicking.
- **Don't second-guess** unless you find new info; first-instinct correctness on multi-choice runs ~80%.

### 10. After the Exam

If you **pass**: Continuing Education (CE) credits keep your cert active for 3 years. Submit logs to CompTIA's CE portal — many activities (Security+ exam, college courses, conferences, ISACA/(ISC)² certs) earn credit.

If you **don't**: read your score breakdown by domain, focus the next 2–4 weeks on the weakest, retake. CompTIA allows immediate retake; after a 2nd fail, a 14-day waiting period applies.

---

## SOC L1 Analogy

Your exam day is a **major incident** in disguise:
- **Detection**: the proctor calls you in.
- **Triage**: pass-1 sweep, mark unknowns.
- **Containment**: PBQs done, time managed.
- **Eradication**: pass-3 second look.
- **Recovery**: submit, walk out.
- **Lessons learned**: domain breakdown → study targeted material if you must retake.

Treat the exam like a 165-minute IR engagement: methodical, calm, time-boxed.

---

## Mnemonics / Cheat Sheet — The "Memory Sheet" To Write On Your Whiteboard

When you start the exam, dump this on your scratch paper:

```
NIST CSF (CSF 2.0):  GIPDRR  (Govern–Identify–Protect–Detect–Respond–Recover)
NIST RMF 7:          PCSIAAM  (Prepare-Categorize-Select-Implement-Assess-Authorize-Monitor)
Cyber Kill Chain:    R-W-D-E-I-C-A
STRIDE:              S-T-R-I-D-E
CVSS bands:          0 / .1-3.9 / 4-6.9 / 7-8.9 / 9-10
SCAP:                CVE-CWE-CCE-CPE-CVSS-OVAL-XCCDF
RFC1918 ranges:      10/8 - 172.16/12 - 192.168/16
Common ports:        21,22,23,25,53,80,88,110,135,139,389,443,445,636,1433,1521,3306,3389
GDPR breach:         72 hours
HIPAA breach:        60 days
PCI scan cadence:    Q90 days + ASV externally
Risk responses:      Accept-Avoid-Mitigate-Transfer
DAC < ABAC < RBAC < RuBAC < MAC (least → most restrictive)
OWASP 2021:          A01-Broken AC | A02-Crypto | A03-Inj | A04-Insecure Design | A05-Misconfig
                     A06-Vuln Comp | A07-Auth | A08-Software/Data Integrity | A09-Logging | A10-SSRF
Cloud models:        IaaS-PaaS-SaaS-FaaS
Shared resp rule:    Data + Identity + Config = always you
SOAR:                Orchestration + Automation + Response
TI standards:        STIX + TAXII + MISP + Sigma + YARA
NIST 800-88 erase:   Clear < Purge < Destroy
```

Carrying this on paper at the start = ~10 free points across the exam.

---

## 5 Practice Questions (Final Cumulative Set)

**Q1.** During an exam scenario, an analyst is told a vulnerability has CVSS 8.4 but is not on the CISA KEV list, while another vulnerability has CVSS 6.5 and IS on the KEV list with EPSS 0.91. The patch window allows only one immediate fix. Which should be patched FIRST and why?
A. The 8.4 vulnerability — higher base CVSS always wins
B. The 6.5 KEV vulnerability — confirmed active exploitation overrides raw CVSS
C. Whichever was discovered first
D. Neither — wait for next quarterly cycle

**Q2.** A SOC analyst observes that a server holding cardholder data is on the same VLAN as standard workstations, and several PCI scans flag this as a finding. Which control directly reduces PCI DSS scope?
A. Increase password length on workstations
B. Network segmentation isolating the cardholder data environment (CDE)
C. Migrate to a different OS
D. Disable Wi-Fi only

**Q3.** Which combination is the BEST detection-and-response stack to investigate an alert that a Linux web server suddenly executed `wget` and `curl` commands followed by an outbound connection to an unfamiliar IP?
A. CloudTrail + IAM audit
B. EDR (process tree + IOC enrichment) + SIEM (correlation across logs) + threat-intel for the destination
C. Microsoft Defender for Office 365 only
D. WAF logs only

**Q4.** A cloud admin granted an IAM user permissions of `Action: "*"` and `Resource: "*"` to "make life easier." A junior analyst is asked to fix this. Which principle and tool BEST guide remediation?
A. Defense-in-depth using only network ACLs
B. Principle of least privilege using IAM Access Analyzer (or equivalent CIEM) to right-size policy from observed usage
C. Defense-in-breadth by adding more administrators
D. Disable IAM entirely

**Q5.** During an interview after passing CySA+, you're asked: *"In a phishing-triage SOAR playbook, what role does the human analyst still play?"* Which answer is BEST?
A. Humans are unnecessary — full automation handles all decisions
B. Humans validate edge cases, approve destructive actions, and refine playbooks based on outcomes
C. Humans only press Enter to start the playbook
D. Humans are responsible for writing all logs by hand

---

### Answer Key & Detailed Explanations

**Q1 — B. The 6.5 KEV vulnerability — confirmed active exploitation overrides raw CVSS.**
Modern risk-based VM weights known-exploited and high-EPSS items above raw severity. (A) is the trap CompTIA loves. (C) and (D) are not principled prioritization.

**Q2 — B. Network segmentation isolating the cardholder data environment (CDE).**
PCI scope is defined by the network reachability of the CDE; segmentation is the explicit, PCI-recognized control to reduce scope. (A), (C), (D) don't directly affect CDE scope.

**Q3 — B. EDR (process tree + IOC enrichment) + SIEM (correlation across logs) + threat-intel for the destination.**
This is a multi-source modern SOC pattern: EDR shows the process tree on the host, SIEM correlates the activity with auth/network/DNS, and threat intel determines if the destination is malicious. CloudTrail (A) targets cloud control plane. (C) is email-focused. (D) is only HTTP layer.

**Q4 — B. Principle of least privilege using IAM Access Analyzer (or equivalent CIEM) to right-size policy from observed usage.**
Least privilege is the foundational principle; modern CIEM tools generate tight policies from real usage telemetry. (A) ignores identity. (C) makes things worse. (D) breaks all access.

**Q5 — B. Humans validate edge cases, approve destructive actions, and refine playbooks based on outcomes.**
SOAR maturity includes governance — humans handle ambiguous cases, gate destructive steps, and improve the system. (A) is dangerous over-automation. (C) and (D) misrepresent the role.

---

> **Final takeaway:** The CySA+ rewards **structured thinking** more than memorization alone. When you read a question, identify (1) the *domain* (frameworks vs vuln mgmt vs IR vs reporting), (2) the *scenario constraint* (regulation, urgency, resource limits), and (3) the *most aligned modern best practice*. Combine that with the cheat-sheet mnemonics from each section, and you're not just passing — you're walking out with the SOC-ready judgement the exam is meant to certify.

**Good luck. Trust your prep. The badge is earned.**
