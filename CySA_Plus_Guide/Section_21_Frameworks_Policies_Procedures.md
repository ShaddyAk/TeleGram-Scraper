# Section 21: Frameworks, Policies, and Procedures

---

## Core Concept

This section is the **foundation of everything** in cybersecurity governance. Before you can detect a threat, respond to an incident, or harden a system, your organization needs a **rulebook** — a set of agreed-upon standards, frameworks, policies, and procedures that tell everyone what to protect, how to protect it, who is responsible, and what happens when something goes wrong.

If cybersecurity is a war, **frameworks, policies, and procedures are the military doctrine.** Without doctrine, soldiers (SOC analysts) don't know their rules of engagement.

---

## Detailed Breakdown

### 1. What is a Framework?

**ELI5:** A framework is like a recipe book for security. It doesn't cook the meal for you, but it tells you the ingredients you need, the steps to follow, and the order to do things.

**Formal Definition:** A framework is a structured set of guidelines, best practices, and standards that an organization voluntarily (or by regulation) adopts to manage cybersecurity risk.

---

### 2. Key Frameworks for CySA+

#### A. NIST Cybersecurity Framework (CSF)

The **gold standard** in the United States. Created by the National Institute of Standards and Technology.

**The 5 Core Functions (6 in CSF 2.0):**

| Function | What it Does | SOC Analogy |
|----------|-------------|-------------|
| **Govern** (new in 2.0) | Establishes cybersecurity strategy & oversight | Management deciding what your SOC monitors |
| **Identify** | Know what you have (assets, risks) | Your Nmap scans discovering all devices |
| **Protect** | Put safeguards in place | Firewall rules, endpoint protection |
| **Detect** | Find threats when they happen | Your Splunk alerts firing |
| **Respond** | Take action on detected threats | Your incident response playbook |
| **Recover** | Get back to normal operations | Restoring from backups |

**Mnemonic:** **"I Prefer Donuts, Rolled & Ready"** (Identify, Protect, Detect, Respond, Recover)

---

#### B. NIST Risk Management Framework (RMF) — SP 800-37

A step-by-step process for managing risk in federal information systems with 7 steps:

1. **Prepare** — Get ready, understand context
2. **Categorize** — Classify systems by impact level (Low/Moderate/High)
3. **Select** — Choose security controls
4. **Implement** — Put controls in place
5. **Assess** — Test if controls work
6. **Authorize** — Management formally accepts the risk
7. **Monitor** — Continuously watch for changes

**Mnemonic:** **"People Can See I Am Always Monitoring"**

---

#### C. ISO 27001 / ISO 27002

- **ISO 27001** = The *requirements* for building an ISMS. The "what you must do."
- **ISO 27002** = The *guidance* on controls. The "how to do it."

**Key difference from NIST:** ISO is international and certifiable — your company can get audited and receive ISO 27001 certification.

---

#### D. MITRE ATT&CK Framework

**Your best friend as a SOC analyst.** A cheat sheet listing every trick a hacker has ever used, organized by category.

**Structure:**
- **Tactics** = The *WHY* (what the attacker is trying to achieve)
- **Techniques** = The *HOW* (the specific method used)
- **Sub-techniques** = More granular details
- **Procedures** = Real-world examples

**SOC L1 Analogy:** When you see a Splunk alert for "powershell.exe spawned from winword.exe," you map that to:
- Tactic: Execution (T1059)
- Technique: Command and Scripting Interpreter: PowerShell (T1059.001)

---

#### E. The Cyber Kill Chain (Lockheed Martin)

A 7-step model showing how an attacker progresses:

1. **Reconnaissance** — Researching the target
2. **Weaponization** — Building the malware/exploit
3. **Delivery** — Sending it (phishing email, USB drop)
4. **Exploitation** — Triggering the vulnerability
5. **Installation** — Dropping persistent malware
6. **Command & Control (C2)** — Establishing communication back to attacker
7. **Actions on Objectives** — Stealing data, destroying systems

**Mnemonic:** **"Really Wicked Deliveries Exploit Installations, Creating Chaos"**

---

#### F. The Diamond Model of Intrusion Analysis

Four points of a diamond representing every intrusion:

- **Adversary** = Who is attacking?
- **Capability** = What tools/techniques are they using?
- **Infrastructure** = What servers/domains/IPs are they using?
- **Victim** = Who is being attacked?

---

### 3. Policies vs. Standards vs. Procedures vs. Guidelines

| Level | What It Is | Enforceability | Example |
|-------|-----------|----------------|---------|
| **Policy** | High-level statement of intent | **Mandatory** | "All employees must use MFA" |
| **Standard** | Specific, measurable requirements | **Mandatory** | "Passwords must be 14+ characters" |
| **Procedure** | Step-by-step instructions | **Mandatory** | "To reset a password: 1. Go to portal..." |
| **Guideline** | Recommendations and suggestions | **Optional** | "We recommend using a password manager" |

**Mnemonic:** **"Please Stop Performing Gymnastics"** (most to least enforceable)

---

### 4. Key Security Policies

| Policy | Purpose |
|--------|---------|
| **Acceptable Use Policy (AUP)** | Defines what users can/can't do with company resources |
| **Data Classification Policy** | Defines sensitivity levels |
| **Incident Response Policy** | Defines how to handle security incidents |
| **Change Management Policy** | Controls how changes are made |
| **Business Continuity Plan (BCP)** | Keeps business running during disaster |
| **Disaster Recovery Plan (DRP)** | Gets IT systems back online after disaster |

---

### 5. Regulatory and Compliance Frameworks

| Regulation | Applies To | Protects |
|-----------|-----------|----------|
| **HIPAA** | Healthcare | Patient health information (PHI) |
| **PCI-DSS** | Credit card handlers | Cardholder data |
| **GDPR** | EU citizen data handlers | Personal data of EU residents |
| **SOX** | Publicly traded companies | Financial records integrity |
| **FISMA** | US Federal agencies | Government information systems |
| **FERPA** | Educational institutions | Student records |

**Mnemonic:** **"Hospitals Pay Good Sums For Education"**

---

### 6. Risk Management Concepts

**Risk = Threat x Vulnerability x Impact**

**Risk Treatment Options:**

| Option | What You Do | Example |
|--------|------------|---------|
| **Mitigate** | Reduce the risk | Install firewall, patch systems |
| **Transfer** | Shift risk to someone else | Buy cyber insurance |
| **Accept** | Acknowledge and live with it | Low-impact risk not worth fixing |
| **Avoid** | Eliminate the activity | Don't store credit card data |

**Mnemonic:** **"Most Teams Accept Avoidance"**

---

### 7. Security Control Categories

**By Function:**

| Category | Purpose | Example |
|----------|---------|---------|
| **Preventive** | Stop attack before it happens | Firewall, MFA |
| **Detective** | Find attack in progress | IDS, Splunk alerts |
| **Corrective** | Fix after attack | Patching, restoring backups |
| **Deterrent** | Discourage attackers | Warning banners, cameras |
| **Compensating** | Alternative when primary isn't feasible | Network segmentation |
| **Directive** | Tell people what to do | Policies, training |

**By Type:**
- **Technical** (Logical) — Firewalls, encryption, IDS
- **Administrative** (Managerial) — Policies, procedures, training
- **Physical** — Locks, guards, fences, cameras

---

## SOC L1 Analogy

**Scenario:** A Splunk alert fires: "Multiple failed SSH login attempts from a foreign IP."

1. **Framework (MITRE ATT&CK):** Tactic: Initial Access -> Technique: Brute Force (T1110)
2. **Policy:** "All unauthorized access attempts must be investigated within 15 minutes"
3. **Standard:** "More than 5 failed logins in 60 seconds = potential brute force"
4. **Procedure:** Verify source IP, check for successful logins, escalate or block
5. **Compliance (NIST CSF):** Maps to Detect -> Respond -> Recover
6. **Kill Chain:** Step 1 (Reconnaissance/Initial Access attempt)

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| NIST CSF Functions | "I Prefer Donuts, Rolled & Ready" |
| NIST RMF Steps | "People Can See I Am Always Monitoring" |
| Cyber Kill Chain | "Really Wicked Deliveries Exploit Installations, Creating Chaos" |
| Policy Hierarchy | "Please Stop Performing Gymnastics" |
| Risk Treatment | "Most Teams Accept Avoidance" |
| Regulations | "Hospitals Pay Good Sums For Education" |
| Diamond Model | "All Criminals Infiltrate Victims" |

---

## 5 Practice Questions

### Question 1

A SOC analyst discovers unusual outbound traffic from a workstation communicating with a known malicious C2 server every 30 seconds. Using the Lockheed Martin Cyber Kill Chain, which phase does this BEST represent?

A) Reconnaissance  
B) Delivery  
C) Command and Control  
D) Actions on Objectives

### Question 2

An organization's CISO issues a document stating: "All sensitive data must be encrypted at rest and in transit." A separate document specifies: "AES-256 for data at rest, TLS 1.3 for data in transit." Which BEST describes these two documents?

A) Guideline and Standard  
B) Policy and Standard  
C) Policy and Procedure  
D) Standard and Procedure

### Question 3

A healthcare organization wants continuous risk management aligned with US federal guidance. Which framework is MOST appropriate?

A) MITRE ATT&CK  
B) NIST Risk Management Framework (SP 800-37)  
C) Lockheed Martin Cyber Kill Chain  
D) Diamond Model of Intrusion Analysis

### Question 4

A SOC team wants to map every alert to adversary behaviors using a knowledge base of real-world TTPs. Which framework should they use?

A) NIST Cybersecurity Framework  
B) ISO 27001  
C) MITRE ATT&CK  
D) PCI-DSS

### Question 5

An organization determines remediation cost exceeds potential impact for a low-severity vulnerability. After documentation and management sign-off, they take no further action. Which risk treatment is this?

A) Risk Mitigation  
B) Risk Avoidance  
C) Risk Transference  
D) Risk Acceptance

---

## Answer Key

**Q1: C)** Regular beaconing to a known malicious server = C2 communication (Kill Chain phase 6).

**Q2: B)** First document is a policy (high-level, mandatory intent). Second is a standard (specific, measurable requirements).

**Q3: B)** NIST RMF provides structured, repeatable risk management for information systems.

**Q4: C)** MITRE ATT&CK catalogs real-world adversary TTPs for detection mapping.

**Q5: D)** Formally acknowledging risk with documentation and management sign-off = risk acceptance.
