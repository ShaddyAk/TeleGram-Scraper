# Section 30: Non-Technical Data and Privacy Controls

---

## Core Concept

Non-technical controls are the **people, policies, and processes** that protect data — not firewalls or encryption, but governance frameworks, legal agreements, training programs, and organizational structures. Technology alone cannot protect data without proper human-focused controls.

**ELI5:** You can have the best vault in the world, but if employees tape the combination to the door, it's useless. Non-technical controls ensure people BEHAVE securely.

---

## Detailed Breakdown

### 1. Data Classification

**Purpose:** Categorize data by sensitivity level so you know how to protect each type.

#### Government/Military Classification:

| Level | Description | Example |
|-------|-------------|---------|
| **Top Secret** | Grave damage to national security | Nuclear codes, spy identities |
| **Secret** | Serious damage to national security | Military plans |
| **Confidential** | Damage to national security | Intelligence reports |
| **Unclassified** | No damage if disclosed | Public information |

#### Corporate/Business Classification:

| Level | Description | Example |
|-------|-------------|---------|
| **Restricted/Confidential** | Highest sensitivity, limited access | Trade secrets, M&A plans |
| **Private/Internal** | Internal use only | Employee records, internal memos |
| **Sensitive** | Could cause harm if disclosed | Customer data, financial reports |
| **Public** | No restrictions | Marketing materials, press releases |

---

### 2. Data Ownership Roles

| Role | Responsibility |
|------|---------------|
| **Data Owner** | Senior management who determines classification and policy (ultimately accountable) |
| **Data Steward** | Day-to-day management of data quality and governance |
| **Data Custodian** | Technical implementation of protections (IT staff — backups, encryption, access) |
| **Data Processor** | Third party that processes data on behalf of the organization |
| **Data Controller** | Determines WHY and HOW personal data is processed (GDPR term) |
| **Data Subject** | The individual whose personal data is being processed |
| **Privacy Officer** | Ensures compliance with privacy laws and regulations |

**Key Distinction:**
- **Data Owner** = Decides WHAT to protect and WHO gets access (executive/business side)
- **Data Custodian** = Implements HOW it's protected (technical/IT side)

---

### 3. Data Lifecycle

```
Create -> Store -> Use -> Share -> Archive -> Destroy
```

| Phase | Key Controls |
|-------|-------------|
| **Create** | Classification at creation, labeling, metadata |
| **Store** | Encryption, access controls, secure location |
| **Use** | Least privilege, monitoring, DLP |
| **Share** | Encryption in transit, authorized recipients, NDAs |
| **Archive** | Retention policies, read-only, integrity checks |
| **Destroy** | Secure sanitization (NIST 800-88), certificate of destruction |

**Key Rule:** Data must be protected at EVERY phase — not just when stored.

---

### 4. Privacy Regulations

| Regulation | Scope | Key Requirements |
|-----------|-------|-----------------|
| **GDPR** | EU citizen data (global reach) | Consent, right to erasure, 72-hour breach notification, DPO required |
| **CCPA/CPRA** | California residents | Right to know, delete, opt-out of sale |
| **HIPAA** | US healthcare | PHI protection, minimum necessary, BAAs required |
| **PCI-DSS** | Credit card data | Encrypt cardholder data, segment networks, quarterly scans |
| **FERPA** | US student education records | Parental consent, right to inspect |
| **GLBA** | US financial institutions | Safeguards rule, privacy notices |
| **COPPA** | Children under 13 (US) | Parental consent for data collection |
| **PIPEDA** | Canadian personal information | Consent, accountability, limiting collection |

#### GDPR Key Principles:

| Principle | Meaning |
|-----------|---------|
| **Lawfulness, Fairness, Transparency** | Legal basis, honest about use |
| **Purpose Limitation** | Collect only for specified purposes |
| **Data Minimization** | Collect only what's necessary |
| **Accuracy** | Keep data correct and updated |
| **Storage Limitation** | Don't keep longer than needed |
| **Integrity & Confidentiality** | Protect appropriately |
| **Accountability** | Demonstrate compliance |

#### GDPR Data Subject Rights:

- Right to be informed
- Right of access
- Right to rectification
- Right to erasure ("right to be forgotten")
- Right to restrict processing
- Right to data portability
- Right to object
- Rights related to automated decision-making

---

### 5. Privacy Impact Assessment (PIA) / Data Protection Impact Assessment (DPIA)

**What:** A systematic evaluation of how a project or system will impact individual privacy.

**When required:** Before implementing any new system that processes personal data (especially GDPR).

**Steps:**
1. Describe the data processing
2. Assess necessity and proportionality
3. Identify and assess privacy risks
4. Determine mitigations for those risks
5. Document decisions and residual risk
6. Consult stakeholders (including DPO)

---

### 6. Security Awareness Training

**Purpose:** Humans are the weakest link — training reduces human error and social engineering success.

| Topic | Content |
|-------|---------|
| **Phishing awareness** | How to identify and report suspicious emails |
| **Password security** | Strong passwords, password managers, no reuse |
| **Social engineering** | Recognizing manipulation tactics |
| **Data handling** | Classification, labeling, proper disposal |
| **Physical security** | Tailgating, clean desk policy, badge use |
| **Incident reporting** | How and when to report security concerns |
| **Acceptable use** | What's allowed with company resources |
| **Mobile security** | Device protection, public WiFi risks |

**Frequency:** At hire + annually + targeted campaigns (phishing simulations)

---

### 7. Organizational Policies

| Policy | Purpose |
|--------|---------|
| **Acceptable Use Policy (AUP)** | Rules for using company IT resources |
| **Data Retention Policy** | How long to keep data, when to destroy |
| **Clean Desk Policy** | No sensitive documents visible when away |
| **Social Media Policy** | What employees can share publicly |
| **BYOD Policy** | Rules for personal devices with corporate data |
| **Incident Response Policy** | Steps when security event occurs |
| **Remote Work Policy** | Security requirements for WFH |
| **Third-Party Risk Policy** | Requirements for vendor security |

---

### 8. Legal and Contractual Controls

| Control | Purpose |
|---------|---------|
| **NDA (Non-Disclosure Agreement)** | Legally binds parties to keep information confidential |
| **BAA (Business Associate Agreement)** | HIPAA-required agreement with third parties handling PHI |
| **DPA (Data Processing Agreement)** | GDPR-required agreement with data processors |
| **SLA (Service Level Agreement)** | Defines uptime, performance, and security commitments |
| **MSA (Master Service Agreement)** | Overall terms for vendor relationship |
| **MOU (Memorandum of Understanding)** | Outlines mutual intent (less formal than contract) |
| **ISA (Interconnection Security Agreement)** | Defines security requirements between connected organizations |

---

### 9. Third-Party Risk Management

| Assessment Type | Purpose |
|----------------|---------|
| **Vendor Security Assessment** | Evaluate vendor's security posture before contracting |
| **SOC 2 Report** | Independent audit of service organization controls |
| **Right to Audit Clause** | Contractual right to audit vendor's security |
| **Supply Chain Assessment** | Evaluate security of vendor's vendors |
| **Ongoing Monitoring** | Continuous evaluation (not just at contract time) |

**SOC Report Types:**
- **SOC 1** — Financial controls (relevant to financial reporting)
- **SOC 2 Type I** — Security controls at a POINT in time
- **SOC 2 Type II** — Security controls OVER A PERIOD of time (more valuable)
- **SOC 3** — Public-facing summary of SOC 2

---

### 10. Data Retention and Disposal

**Retention Policy Must Define:**
- What data to keep
- How long to keep it
- Where to store it
- Who is responsible
- How to securely destroy when expired

**Common Retention Periods:**
- Tax records: 7 years
- Employee records: Duration of employment + 7 years
- Medical records: Varies by state (often 6-10 years)
- PCI-DSS logs: 1 year
- HIPAA records: 6 years

---

## SOC L1 Analogy

**Scenario:** During an investigation, you discover an employee emailing customer PII to a personal Gmail account.

1. **Policy check:** Does the AUP prohibit this? (Almost certainly yes)
2. **Regulation check:** Is this GDPR/HIPAA-covered data? (Determines severity)
3. **Data classification:** What sensitivity level is this data?
4. **Response:** Document, report to privacy officer, follow incident response procedure
5. **Non-technical controls that should have prevented this:** Training, DLP policy awareness, clean desk policy, data handling procedures

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| Data lifecycle | "CSUSAD" = Create, Store, Use, Share, Archive, Destroy |
| Data roles | "Owner Commands, Steward Manages, Custodian Implements" |
| GDPR principles | "LPD-ASIA" = Lawfulness, Purpose limitation, Data minimization, Accuracy, Storage limitation, Integrity, Accountability |
| SOC report types | "1=Financial, 2=Security, 3=Summary" and "Type I=Point, Type II=Period" |
| Privacy assessments | "PIA before you play" (do assessment BEFORE deploying system) |
| Training frequency | "Hire + Annual + Targeted" |
| Retention rule | "Keep only what's needed, destroy what's not" |
| NDA vs BAA | "NDA=Secrecy, BAA=HIPAA vendor, DPA=GDPR vendor" |

---

## 5 Practice Questions

### Question 1
In an organization, who is ultimately ACCOUNTABLE for determining the classification level of data and who may access it?

A) Data Custodian  
B) Data Owner  
C) Privacy Officer  
D) System Administrator

### Question 2
A company wants to verify that its cloud provider maintains effective security controls over a sustained period. Which report type is MOST appropriate to request?

A) SOC 1 Type I  
B) SOC 2 Type I  
C) SOC 2 Type II  
D) SOC 3

### Question 3
Under GDPR, an individual requests that an organization delete all personal data associated with them. Which right is this person exercising?

A) Right to access  
B) Right to data portability  
C) Right to erasure (right to be forgotten)  
D) Right to restrict processing

### Question 4
An organization is planning to deploy a new customer tracking system that will process significant amounts of personal data. Under GDPR, what should be conducted BEFORE implementation?

A) Penetration test  
B) Data Protection Impact Assessment (DPIA)  
C) SOC 2 audit  
D) Vulnerability scan

### Question 5
Which legal agreement is SPECIFICALLY required by HIPAA when a covered entity shares Protected Health Information with a third-party service provider?

A) Non-Disclosure Agreement (NDA)  
B) Service Level Agreement (SLA)  
C) Business Associate Agreement (BAA)  
D) Memorandum of Understanding (MOU)

---

## Answer Key

**Q1: B)** Data Owner — senior management who is ultimately accountable for data classification and access decisions.

**Q2: C)** SOC 2 Type II — evaluates security controls over a period of time (typically 6-12 months), proving sustained effectiveness.

**Q3: C)** Right to erasure/right to be forgotten — GDPR Article 17 allows data subjects to request deletion.

**Q4: B)** DPIA is required under GDPR before processing that is likely to result in high risk to individuals.

**Q5: C)** HIPAA specifically requires a BAA when sharing PHI with business associates (third-party processors).
