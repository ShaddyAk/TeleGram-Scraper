# Section 21: Frameworks, Policies, and Procedures

## Section Title & Core Concept

**Core Concept:** A *framework* is a pre-built blueprint of best practices that tells an organization **what** to protect and **how** to organize that protection. *Policies* are the high-level rules ("you MUST do this"), *standards* enforce uniform implementation ("everyone uses AES-256"), *procedures* are the step-by-step recipes, and *guidelines* are the friendly suggestions. As a SOC L1 analyst, every alert you triage and every report you write traces back to one of these documents.

---

## Detailed Breakdown

### 1. The Governance Hierarchy (The "Pyramid of Rules")

Imagine a corporation as a pizza shop. The owner says **"All food must be safe to eat"** — that is a **policy**. Then the manager says, **"Every pizza must be cooked at 450°F for 12 minutes"** — that is a **standard**. The line cook is given a printed checklist: *Step 1, preheat oven; Step 2, place pizza on stone…* — that is a **procedure**. The poster on the wall saying **"It's a good idea to wash your hands often"** is a **guideline**.

| Level | What it is | Mandatory? | Example |
|---|---|---|---|
| **Policy** | High-level statement of intent from senior leadership | Yes | *"The company shall protect customer data."* |
| **Standard** | Specific, measurable rules to enforce a policy | Yes | *"All data at rest is encrypted with AES-256."* |
| **Procedure** | Step-by-step instructions | Yes (when invoked) | *"To enroll a new user, run scripts 1–4 in order."* |
| **Guideline** | Recommendations / best practices | No | *"Consider rotating passwords every 90 days."* |

**Why the exam loves this:** Many CySA+ questions describe a scenario and ask you to identify *which document type* the analyst should reference. If the question says "mandatory and specific" → standard. "Suggested" → guideline. "Top-down statement" → policy. "How to do it" → procedure.

### 2. The Big Cybersecurity Frameworks

Frameworks fall into three buckets: **Risk-based**, **Prescriptive**, and **Industry-specific**.

#### A. NIST Cybersecurity Framework (NIST CSF) — *the favorite*
Developed by the US National Institute of Standards and Technology. Voluntary but considered the *de facto* US private-sector standard. Built around **five core Functions** (the heart of the exam):

1. **Identify** — Know your assets, data, risks. (You can't protect what you don't know exists.)
2. **Protect** — Put controls in place (firewalls, IAM, training).
3. **Detect** — Find anomalies (this is where the SOC analyst lives — SIEM rules, IDS).
4. **Respond** — Contain and eradicate (incident response).
5. **Recover** — Restore normal operations (DR/BCP).

CSF 2.0 (released Feb 2024) added a sixth function on top: **Govern** — sets the risk-management strategy that wraps around the other five.

#### B. NIST SP 800-Series — *the deep technical bible*
- **SP 800-53** — Master catalog of 1,000+ security & privacy controls for federal systems. Organized into 20 *control families* (AC, AU, IR, RA, etc.).
- **SP 800-37** — Risk Management Framework (RMF), the 7-step process: Prepare → Categorize → Select → Implement → Assess → Authorize → Monitor.
- **SP 800-61** — Computer Security Incident Handling Guide (the IR Bible).
- **SP 800-171** — Protecting Controlled Unclassified Information (CUI) for contractors.

#### C. ISO/IEC 27000 Series — *international counterpart*
- **ISO 27001** — Specifies the *Information Security Management System (ISMS)*. You get certified against this.
- **ISO 27002** — A code of practice with 93 specific controls (companion to 27001).
- **ISO 27005** — Risk management.
- **ISO 27017 / 27018** — Cloud and personal-data-in-cloud guidance.

#### D. CIS Controls (formerly SANS Top 20)
The **Center for Internet Security** publishes 18 prioritized, action-oriented controls (CIS v8). They are *prescriptive* — meaning they tell you exactly what to do (e.g., "Maintain an inventory of all enterprise assets"). Three Implementation Groups (IG1, IG2, IG3) scale by org size.

#### E. COBIT (Control Objectives for Information & Related Technologies)
From ISACA — focused on **IT governance and aligning IT to business goals**. Heavy on management and audit — appears in compliance questions.

#### F. ITIL (Information Technology Infrastructure Library)
A service-management framework. You'll see it for **Change Management**, **Incident Management**, and **Problem Management**. Different from "security incident" — ITIL incident = "any disruption to a service."

#### G. SABSA (Sherwood Applied Business Security Architecture)
Risk-driven enterprise security architecture using a 6×6 matrix of layers (Contextual → Conceptual → Logical → Physical → Component → Operational) and "what/why/how/who/where/when" questions.

#### H. TOGAF (The Open Group Architecture Framework)
Enterprise architecture framework. Less security-focused, but knowing it's the "EA framework" can help eliminate wrong answers.

### 3. Threat-Modeling Frameworks (FAVORITES of CySA+)

#### MITRE ATT&CK
A **knowledge base of adversary tactics and techniques**, mapped to real-world observed behavior. Organized as a matrix: columns are **Tactics** (the *why* — Initial Access, Execution, Persistence, Privilege Escalation, Defense Evasion, Credential Access, Discovery, Lateral Movement, Collection, Command & Control, Exfiltration, Impact — 14 in Enterprise). Rows are **Techniques** (the *how*) and **Sub-techniques**. Each technique has an ID like **T1059** (Command and Scripting Interpreter).

#### Cyber Kill Chain (Lockheed Martin) — 7 stages
1. Reconnaissance
2. Weaponization
3. Delivery
4. Exploitation
5. Installation
6. Command & Control (C2)
7. Actions on Objectives

#### Diamond Model of Intrusion Analysis
Every event has 4 corners: **Adversary, Capability, Infrastructure, Victim**. Pivot from any corner to find the others.

#### STRIDE (Microsoft)
Threat-categorization for software design: **Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege**.

### 4. Compliance & Regulation (the "Auditor's Bible")

| Regulation | Scope | Key Idea |
|---|---|---|
| **PCI DSS** | Anyone handling card data | 12 requirements, quarterly ASV scans |
| **HIPAA** | US healthcare PHI | Privacy Rule + Security Rule |
| **SOX** | US public companies | Financial reporting integrity (Sec 302/404) |
| **GDPR** | EU personal data | 72-hour breach notification, data subject rights |
| **GLBA** | US financial institutions | Safeguards Rule |
| **FERPA** | US education records | Student privacy |
| **CCPA/CPRA** | California consumers | "Right to delete" |
| **FedRAMP** | US gov cloud providers | Standardized cloud authorization |

### 5. The Risk Lifecycle (the engine behind every framework)
1. **Risk Identification** — what could go wrong?
2. **Risk Assessment** — qualitative (High/Med/Low) or quantitative (ALE = SLE × ARO).
3. **Risk Response** — Accept, Avoid, Mitigate, Transfer.
4. **Risk Monitoring** — continuous.

Quantitative formulas you MUST know:
- **SLE** (Single Loss Expectancy) = Asset Value × Exposure Factor
- **ARO** (Annualized Rate of Occurrence) = how many times per year
- **ALE** (Annualized Loss Expectancy) = SLE × ARO

### 6. Audits, Assessments, and Attestations
- **Audit** — formal verification by a 3rd party against a standard. Pass/fail.
- **Assessment** — internal or external, looks for gaps but is advisory.
- **SOC 2 Report** — service-organization controls report (Type I = point-in-time, Type II = over a period).
- **Attestation** — signed statement that controls are in place.

---

## SOC L1 Analogy

Think of you, the L1 analyst, sitting at your **Splunk** console. An alert fires: *"Unusual outbound traffic from finance workstation to a foreign IP."* What now?

1. Your **Incident Response Procedure** (NIST 800-61 derived) tells you the exact ticket workflow: triage → categorize → escalate at threshold X.
2. Your **Acceptable Use Policy** tells you whether that user should ever talk to that country.
3. **MITRE ATT&CK** lets you map the behavior: outbound encrypted traffic to a rare ASN = **T1071 (Application Layer Protocol)** under the **Command & Control** tactic. You add this tag to the ticket.
4. The **NIST CSF Detect → Respond** functions are *literally* what your job is in that moment.
5. If the workstation handled cardholder data, **PCI DSS Requirement 12.10** mandates an IR plan and you escalate accordingly.

In **Wireshark**, when you decode a packet and notice a TLS handshake to a known C2 domain, you're feeding evidence into the **Diamond Model** (Adversary's Infrastructure → Victim).

So the frameworks aren't bedtime reading — they are the **rails** every alert in your SIEM rides on.

---

## Mnemonics / Cheat Sheet

- **NIST CSF Functions:** **"I Protect Dogs Running Recklessly"** → **I**dentify, **P**rotect, **D**etect, **R**espond, **R**ecover. (CSF 2.0 adds **G**overn on top → "**G**ood **I**dea **P**rotect **D**ogs **R**unning **R**ecklessly".)
- **NIST RMF 7 steps:** **"Please Can Sally Implement A Awesome Monitor"** → **P**repare, **C**ategorize, **S**elect, **I**mplement, **A**ssess, **A**uthorize, **M**onitor.
- **Cyber Kill Chain 7:** **"Reluctant Wizards Don't Eat Indian Curry Always"** → **R**econ, **W**eaponize, **D**eliver, **E**xploit, **I**nstall, **C**2, **A**ctions.
- **STRIDE:** Just remember the word "STRIDE" → **S**poofing, **T**ampering, **R**epudiation, **I**nformation disclosure, **D**oS, **E**levation of privilege.
- **Risk Response options:** **"AAMT"** → **A**ccept, **A**void, **M**itigate, **T**ransfer.
- **MITRE ATT&CK first 4 tactics (most-tested):** **"I Eat Pasta Privately"** → **I**nitial Access, **E**xecution, **P**ersistence, **P**rivilege Escalation.
- **Document Hierarchy (top→bottom):** **"PSPG"** → **P**olicy, **S**tandard, **P**rocedure, **G**uideline.
- **ALE Formula:** *"Annual Loss = Single Loss × How Often"* → **ALE = SLE × ARO**.

---

## 5 Practice Questions

**Q1.** Sarah, a SOC L1 analyst, observes an alert that an internal host has communicated with an IP address belonging to a known nation-state APT group. She wants to map the technique used to a globally recognized adversary-behavior knowledge base so the IR team can predict the attacker's next move. Which framework should she reference?
A. NIST SP 800-53
B. ISO/IEC 27001
C. MITRE ATT&CK
D. COBIT 2019

**Q2.** A compliance officer asks the CISO to provide a document that *mandates* the use of multi-factor authentication for all administrators. The CISO already has a high-level statement that says "the organization will protect privileged accounts." Which document type does the compliance officer specifically need next?
A. Guideline
B. Policy
C. Standard
D. Baseline configuration

**Q3.** During a tabletop exercise, the team is following the seven-step Cyber Kill Chain. The red team has already conducted reconnaissance, weaponized a malicious Word document, and emailed it to an employee who opened it and triggered macro execution. Which Kill Chain stage does the macro execution represent?
A. Delivery
B. Exploitation
C. Installation
D. Command and Control

**Q4.** A risk analyst calculates that a ransomware event would cost the company $500,000 in lost productivity per occurrence, with an estimated probability of 0.25 per year. What is the Annualized Loss Expectancy (ALE)?
A. $125,000
B. $250,000
C. $500,000
D. $2,000,000

**Q5.** Your organization is a US healthcare provider that recently expanded into the EU and accepts credit-card payments via its patient portal. Which combination of regulatory frameworks must the SOC team consider when designing logging and incident-response procedures?
A. SOX, GLBA, FERPA
B. HIPAA, GDPR, PCI DSS
C. FedRAMP, FISMA, COPPA
D. CCPA, CMMC, ITAR

---

### Answer Key & Detailed Explanations

**Q1 — C. MITRE ATT&CK.**
ATT&CK is *the* knowledge base that maps observed adversary tactics, techniques, and procedures (TTPs). NIST 800-53 is a control catalog (A — defensive controls, not adversary behavior). ISO 27001 specifies an ISMS (B — governance, not adversary mapping). COBIT (D) is IT governance for aligning IT to business goals. Only ATT&CK gives you tactic→technique mapping for predicting the next attacker move.

**Q2 — C. Standard.**
A *policy* (which already exists in the scenario) is the high-level intent. A *standard* enforces specific, mandatory implementation details — exactly what "MFA for all admins" represents. A *guideline* (A) is suggested, not mandatory. A *baseline configuration* (D) is a hardening template, not the rule itself.

**Q3 — B. Exploitation.**
The Cyber Kill Chain stages are: Reconnaissance → Weaponization → Delivery → **Exploitation** → Installation → C2 → Actions on Objectives. The phishing email arriving = Delivery. The macro running and abusing the application = Exploitation. Installation would be a payload dropper persisting on disk afterwards. C2 would be the established outbound channel.

**Q4 — A. $125,000.**
ALE = SLE × ARO = $500,000 × 0.25 = **$125,000**. Always multiply, never add. (Don't be fooled by $250,000 — that would be ARO of 0.5.)

**Q5 — B. HIPAA, GDPR, PCI DSS.**
HIPAA is mandatory because they are a US healthcare provider handling PHI. GDPR applies because they process EU data subjects (regardless of where the company is headquartered). PCI DSS applies because they accept payment card data. SOX (A) is for public-company financial reporting. FedRAMP (C) is for US gov cloud. ITAR (D) is for arms-related export control. Only B captures all three relevant scopes.

---

> **Section 21 takeaway for the exam:** When you read a question, look for keywords. "Mandatory + specific" = standard; "voluntary + best-practice" = guideline; "adversary behavior" = MITRE ATT&CK; "calculate annual loss" = ALE = SLE × ARO; "5 functions" = NIST CSF; "7 phases attack" = Cyber Kill Chain.
