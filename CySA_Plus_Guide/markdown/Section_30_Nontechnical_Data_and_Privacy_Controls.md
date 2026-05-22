# Section 30: Non-technical Data and Privacy Controls

## Section Title & Core Concept

**Core Concept:** Long before any encryption key or DLP rule, data is governed by **paperwork** — classifications, ownership, contracts, retention schedules, and privacy laws. *Non-technical* controls are people-and-process controls: classify the data, decide who owns it, define how long to keep it, agree with partners on how it can be shared, and assess privacy risk before launching anything new. Skip these controls and *all* technical controls become un-tunable. CySA+ asks where each non-technical artifact fits in the data lifecycle.

---

## Detailed Breakdown

### 1. Data Classification — the foundation

You can't apply controls if you don't know how sensitive the data is. Classification labels drive *every* downstream decision: encryption strength, access list size, retention period, destruction method.

#### Common Classification Schemes

**Government / Defense:**
- **Top Secret**
- **Secret**
- **Confidential**
- **Unclassified** (sometimes split into **Controlled Unclassified Information / CUI** and **Public**)

**Private sector (typical):**
- **Restricted / Highly Confidential** — catastrophic harm if exposed (trade secrets, M&A, root keys)
- **Confidential** — significant harm (PII, source code, contracts)
- **Internal / Internal Use Only** — moderate harm (org charts, internal docs)
- **Public** — no harm (marketing copy)

**Privacy-specific labels (often layered on top):**
- **PII** — Personally Identifiable Information
- **PHI** — Protected Health Information (HIPAA)
- **PCI / Cardholder Data** — primary account number (PAN), card data
- **CUI** — Controlled Unclassified Information (US fed)
- **Trade Secret / Intellectual Property**

#### Steps in classification
1. **Identify** data assets.
2. **Owner assigns** classification per documented criteria.
3. **Label** the data (header/footer, file metadata, DLP tag).
4. **Apply** controls keyed to the label.
5. **Reclassify** as it ages or value changes.

### 2. Data Roles & Responsibilities (high-yield exam content)

| Role | Definition | Typical Person |
|---|---|---|
| **Data Owner** | Senior manager **accountable** for the data. Sets classification & policy. | Business unit VP |
| **Data Steward** | Day-to-day **quality and meaning** of the data | Business analyst |
| **Data Custodian** | Implements technical controls (storage, backup, access) | IT / DBA |
| **Data Subject** | The natural person the data is about (esp. GDPR) | The actual customer/employee |
| **Data Controller** (GDPR) | Decides **purpose & means** of processing | The company collecting the data |
| **Data Processor** (GDPR) | Processes data **on behalf of** the controller | A SaaS vendor, payroll provider |
| **Data Protection Officer (DPO)** | Independent privacy advisor, mandatory under some regs | Privacy lead |
| **Privacy Officer / Chief Privacy Officer (CPO)** | Owns enterprise privacy program | Senior exec |

> **Easy memory hook:** *Owner = accountable*, *Custodian = responsible*, *Steward = data integrity*, *Subject = the human*.

### 3. Data Lifecycle

NIST and ISO use slightly different phases; the most common 6-stage model:

1. **Create / Collect** — generate, ingest, receive.
2. **Store** — file system, database, cloud bucket.
3. **Use / Process** — analytics, app processing.
4. **Share / Transmit** — disclose to internal/external parties.
5. **Archive** — long-term retention.
6. **Destroy / Dispose** — secure sanitization (NIST 800-88).

Each stage needs a control (technical *and* non-technical). **Retention schedule** says how long; **destruction policy** says how to end it.

### 4. Privacy Principles & Frameworks

#### GDPR (General Data Protection Regulation, EU 2018) — the most-tested
**Key principles (Article 5):** *"LFPI-AAS"*
- **Lawfulness, fairness, transparency**
- **Purpose limitation** — only the purpose collected
- **Data minimization** — only what's needed
- **Accuracy**
- **Storage limitation** — keep no longer than needed
- **Integrity & confidentiality** (security)
- **Accountability**

**Lawful bases for processing:** consent, contract, legal obligation, vital interests, public task, legitimate interests.

**Data subject rights (the "Big 8"):**
1. Right to be informed
2. Right of access (DSAR — Data Subject Access Request)
3. Right to rectification
4. Right to erasure ("right to be forgotten")
5. Right to restrict processing
6. Right to data portability
7. Right to object
8. Rights related to automated decision-making

**Breach notification:** within **72 hours** to the supervisory authority; "without undue delay" to data subjects when high risk.

**Penalties:** up to **4% of global annual turnover** OR **€20 million**, whichever is *greater*.

#### CCPA / CPRA (California, US)
- "Right to know," "right to delete," "right to opt-out of sale," "right to limit sensitive PI."
- Threshold: ≥ $25M revenue OR 100K+ consumers OR 50% revenue from data sale.
- Penalty: $2,500–$7,500 per violation (intentional).

#### HIPAA Privacy Rule
- Applies to "covered entities" (hospitals, health plans) and "business associates."
- **Minimum necessary** standard for PHI use/disclosure.
- **Notice of Privacy Practices** must be given.
- Breach notification: within **60 days**; HHS posts on the "Wall of Shame" for breaches >500 records.

#### Other privacy laws to recognize
- **GLBA (US Financial)** — Privacy Rule + Safeguards Rule.
- **FERPA (US Education)** — student records.
- **COPPA (US Children)** — under 13.
- **PIPEDA (Canada)**.
- **LGPD (Brazil)** — GDPR-flavored.
- **PDPA (Singapore)**.
- **APEC Privacy Framework** — multi-country.
- **NIST Privacy Framework** — voluntary, like NIST CSF for privacy with five Functions: Identify-P / Govern-P / Control-P / Communicate-P / Protect-P.

### 5. Privacy by Design (PbD) — Cavoukian's 7 Principles

1. **Proactive not Reactive** — anticipate risk.
2. **Privacy as the Default Setting**.
3. **Privacy Embedded into Design**.
4. **Full Functionality** — Positive-Sum, not zero-sum.
5. **End-to-End Security** — full lifecycle protection.
6. **Visibility and Transparency**.
7. **Respect for User Privacy** — keep it user-centric.

### 6. Privacy Impact Assessment (PIA) / DPIA

A formal review *before* a new system or process collects/uses personal data.

- **PIA (US/general)**: identifies and mitigates privacy risks early. NIST 800-53 PIA control.
- **DPIA (GDPR Article 35)**: required when processing is "likely to result in a high risk." Mandatory for large-scale special-category data, public surveillance, etc.

DPIA contents:
- Description of processing
- Necessity & proportionality assessment
- Risks to data subjects
- Mitigation measures
- DPO consultation

### 7. Contractual Controls (the lawyer's toolbox)

| Document | Purpose |
|---|---|
| **NDA (Non-Disclosure Agreement)** | Bind parties to confidentiality |
| **MOU (Memorandum of Understanding)** | High-level cooperation, often non-binding |
| **MSA (Master Service Agreement)** | Umbrella commercial terms |
| **SLA (Service Level Agreement)** | External, measurable performance metrics |
| **OLA (Operational Level Agreement)** | Internal between IT teams |
| **DPA (Data Processing Agreement)** | GDPR-required between controller and processor |
| **BAA (Business Associate Agreement)** | HIPAA-required between covered entity and business associate |
| **DSAA / DSA** | Data Sharing Agreement |
| **ISA (Interconnection Security Agreement)** | NIST 800-47 — between two systems sharing data |
| **SCC (Standard Contractual Clauses)** | EU mechanism for cross-border data transfer |
| **Right-to-Audit** clauses | Allow customer to assess vendor controls |

Vendor risk steps: **due diligence → contract → ongoing monitoring → offboarding**.

### 8. Data Sovereignty, Residency, & Cross-Border Transfer

- **Data Sovereignty** — data is subject to the laws of the country where it physically resides.
- **Data Residency** — *where* the data is physically stored.
- **Data Localization** — *legal requirement* to store data in-country (Russia, China, India for some categories).
- **Cross-border transfer mechanisms (EU)**: SCCs, Binding Corporate Rules (BCRs), Adequacy Decisions, EU-US Data Privacy Framework (replaced Privacy Shield in 2023).

### 9. Retention, Records Management, and Legal Hold

- **Retention schedule** — how long each data type is kept (driven by regulation, contract, business need).
- **Minimum & maximum retention** — keep too short = compliance failure; too long = breach risk.
- **Legal hold (preservation hold)** — overrides destruction during litigation/investigation.
- **Records destruction** — documented, witnessed, certificate of destruction.
- **NIST 800-88** for sanitization (see Section 28).

### 10. Anonymization vs. Pseudonymization (privacy ladder)

| Term | Reversible? | GDPR view |
|---|---|---|
| **Anonymization** | No — irreversible | Out of GDPR scope |
| **Pseudonymization** | Yes — with extra info | Still personal data, but reduced risk |
| **De-identification** | Sometimes | HIPAA Safe Harbor / Expert Determination |
| **Tokenization / Masking / Encryption** | Yes | Personal data still |

### 11. Awareness, Training & Culture

- **Annual security awareness training** mandated by HIPAA, PCI 12.6, and most regulations.
- **Phishing simulations** — track click rate, target retraining.
- **Role-based training** — developers (secure coding), executives (whaling), HR (insider risk).
- **Acceptable Use Policy (AUP)** — every user signs.
- **Code of Conduct / Ethics**.
- **Insider-threat program** (CISA Insider Threat Mitigation Guide).

### 12. Common Non-Technical Findings

- Data not classified.
- Owner not assigned.
- Retention schedule absent or ignored.
- Vendor lacks DPA / BAA.
- Cross-border transfer with no SCCs.
- Legal hold not honored — data deleted during lawsuit.
- DPIA never conducted.
- Awareness training overdue.

---

## SOC L1 Analogy

You're not just chasing alerts — every triage decision references a non-technical artifact:

1. **Splunk DLP alert**: file labeled *"Confidential — PII"* uploaded to Dropbox from an HR laptop.
2. You pull the **data classification standard** to confirm "Confidential PII" requires manager approval before external sharing.
3. You check the **HR data owner's** inventory and confirm no waiver exists.
4. You consult the **DPA and Acceptable Use Policy** — is Dropbox an approved processor? No.
5. **Privacy team** is engaged: under GDPR Article 33 your org may face a 72-hour clock if EU subjects are involved. You log the date/time of detection.
6. **Legal** issues a **legal hold** so the laptop and Dropbox tenant aren't deleted during investigation.
7. The IR ticket is enriched with the policy IDs, retention schedule, owner contact — all *non-technical* controls that make the technical investigation defensible.

Without classification, ownership, and retention you'd just see "file moved." Non-technical controls give the alert *meaning*.

---

## Mnemonics / Cheat Sheet

- **GDPR Principles:** **"LFPI-AAS"** → Lawfulness, Purpose Limitation, Data Minimization, Accuracy, Storage Limitation, Integrity & Confidentiality, Accountability. (Mnemonic: "**L**awyers **F**ind **P**rivacy **I**ssues, **A**ccountants **A**udit **S**ecurity.")
- **GDPR breach window: 72 hours**. **HIPAA breach: 60 days**.
- **GDPR fine cap: 4% global turnover or €20M**.
- **Data role hierarchy:** **Owner → Steward → Custodian → Subject** ("**O**ne **S**oldier **C**overs **S**ubject").
- **GDPR roles: Controller > Processor > Sub-processor**.
- **Privacy-by-Design:** "**Cavoukian's 7**" — proactive, default, embedded, full functionality, end-to-end, visibility, user respect.
- **Contracts trio (always memorize):** **NDA = secrecy; SLA = service; DPA = data**.
- **HIPAA paperwork = BAA; GDPR paperwork = DPA + SCCs**.
- **Sovereignty vs Residency vs Localization:** "**Law lives where bytes live**" — sovereignty = legal jurisdiction.
- **Anonymized = gone; Pseudonymized = hidden but reversible**.

---

## 5 Practice Questions

**Q1.** A retail company stores customer names, payment cards, and email addresses. Within the GDPR framework, the company decides what data to collect and how to use it. Which role does the company occupy?
A. Data Subject
B. Data Controller
C. Data Processor
D. Data Custodian

**Q2.** During an incident, a SOC analyst confirms personal data of EU customers was exfiltrated at 14:00 UTC on Monday. By what time MUST the supervisory authority be notified under GDPR?
A. Within 24 hours
B. Within 72 hours of becoming aware
C. Within 7 days
D. Within 30 days

**Q3.** Which document is REQUIRED between a HIPAA-covered entity and any vendor that handles PHI on its behalf?
A. SLA
B. NDA
C. BAA (Business Associate Agreement)
D. ISA

**Q4.** A privacy officer is launching a new patient-portal that will process special-category health data of EU subjects. Which assessment is MANDATORY before deployment under GDPR?
A. SOC 2 Type II audit
B. Penetration test
C. Data Protection Impact Assessment (DPIA)
D. Business continuity plan review

**Q5.** A senior business executive is accountable for the classification, value, and lifecycle decisions of customer data, while the IT team operates the storage systems and backups. Which role pairing best describes this division?
A. The executive is the Data Custodian; IT is the Data Owner
B. The executive is the Data Owner; IT is the Data Custodian
C. Both are Data Subjects
D. Both are Data Stewards

---

### Answer Key & Detailed Explanations

**Q1 — B. Data Controller.**
Under GDPR, the **Controller** decides the *purpose and means* of processing. The retailer is choosing what to collect and why. A Processor (C) only acts on the controller's instructions (e.g., a payroll vendor). The Data Subject (A) is the customer themself. Custodian (D) is a US-style technical-operations role.

**Q2 — B. Within 72 hours of becoming aware.**
GDPR Article 33 sets the **72-hour** notification clock to the supervisory authority. Notification to data subjects is "without undue delay" if there's a high risk to their rights and freedoms. 24 hours (A) is too aggressive. 7/30 days (C/D) too long.

**Q3 — C. BAA (Business Associate Agreement).**
HIPAA requires a BAA whenever a Business Associate (vendor) creates, receives, maintains, or transmits PHI on behalf of a Covered Entity. SLA (A) covers service performance, not regulated data. NDA (B) is general confidentiality. ISA (D) is the NIST 800-47 system-to-system interconnection agreement.

**Q4 — C. Data Protection Impact Assessment (DPIA).**
GDPR Article 35 *requires* a DPIA when processing is likely to result in high risk — special-category (health) data and large-scale processing fit this. SOC 2 (A) and pen tests (B) are useful but not GDPR-mandated for this scenario. BCP (D) is operational continuity, not a privacy assessment.

**Q5 — B. The executive is the Data Owner; IT is the Data Custodian.**
The Data Owner is *accountable* for classification and policy decisions. The Data Custodian *implements and maintains* the technical controls. (A) reverses the roles. (C) — Data Subjects are the individuals the data describes. (D) — Stewards focus on data quality/meaning, not classification authority.

---

> **Section 30 takeaway for the exam:** Memorize the GDPR breach window (**72 hours**), HIPAA's BAA requirement, the **data role hierarchy** (Owner / Steward / Custodian / Subject) and the **GDPR controller / processor split**. Recognize PIA vs DPIA, NDA vs DPA vs BAA. Tie every privacy decision back to **classification + ownership + retention + contractual obligation**.
