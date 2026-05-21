# Section 26: Identity and Access Management Solutions

---

## Core Concept

Identity and Access Management (IAM) answers two critical questions: **"Who are you?"** (Authentication) and **"What are you allowed to do?"** (Authorization). IAM is the gatekeeper of your entire infrastructure — if it fails, attackers get the keys to everything.

---

## Detailed Breakdown

### 1. The IAM Fundamentals: IAAA

| Component | Question | Example |
|-----------|----------|---------|
| **Identification** | Who claims to be? | Username, email, badge number |
| **Authentication** | Can they prove it? | Password, fingerprint, token |
| **Authorization** | What can they access? | File permissions, role-based access |
| **Accounting** | What did they do? | Audit logs, session records |

**Mnemonic:** **"I Am Always Accountable"** (Identification, Authentication, Authorization, Accounting)

---

### 2. Authentication Factors

| Factor | Category | Examples |
|--------|----------|---------|
| **Something you know** | Knowledge | Password, PIN, security question |
| **Something you have** | Possession | Smart card, token, phone (SMS/app) |
| **Something you are** | Inherence (biometric) | Fingerprint, retina, face, voice |
| **Somewhere you are** | Location | GPS, IP geolocation |
| **Something you do** | Behavior | Typing pattern, gait analysis |

**MFA (Multi-Factor Authentication):** Using TWO OR MORE different categories. Two passwords is NOT MFA (same category).

---

### 3. Authentication Protocols

#### Kerberos (Port 88):
- Default in Active Directory environments
- Uses tickets (TGT = Ticket Granting Ticket)
- Key Distribution Center (KDC) issues tickets
- **SSO enabled** — authenticate once, access many services
- **Weakness:** Pass-the-Ticket, Golden Ticket, Kerberoasting attacks

**ELI5:** Kerberos is like a concert wristband system. You prove your ID at the main gate (KDC), get a wristband (TGT), then show it to access different stages (services) without re-proving identity.

#### LDAP / LDAPS (Port 389/636):
- Queries directory services (Active Directory)
- LDAPS adds TLS encryption
- Used to look up user attributes, group memberships

#### RADIUS (Port 1812/1813):
- Remote Authentication Dial-In User Service
- Centralizes authentication for network devices (VPN, WiFi, switches)
- Encrypts only the password (not the entire session)
- **Mnemonic:** "RADIUS = Remote Access Dial-In"

#### TACACS+ (Port 49):
- Terminal Access Controller Access-Control System Plus
- Cisco-developed, encrypts ENTIRE packet (better than RADIUS)
- Separates authentication, authorization, and accounting
- **Use case:** Managing network device access (routers, switches)

| Feature | RADIUS | TACACS+ |
|---------|--------|---------|
| Encryption | Password only | Entire packet |
| Protocol | UDP | TCP |
| AAA Separation | Combined | Separated |
| Best for | Network access (WiFi, VPN) | Device administration |

#### SAML (Security Assertion Markup Language):
- XML-based SSO for web applications
- Three roles: Principal (user), IdP (Identity Provider), SP (Service Provider)
- **Use case:** Enterprise SSO (e.g., logging into Salesforce with your corporate AD credentials)

#### OAuth 2.0:
- Authorization framework (NOT authentication!)
- Grants access tokens for API access
- **Use case:** "Login with Google/Facebook" — grants access without sharing password

#### OpenID Connect (OIDC):
- Authentication layer BUILT ON TOP of OAuth 2.0
- Adds identity verification to OAuth's authorization
- **Use case:** Modern web/mobile app SSO

**Key Distinction:**
- SAML = Enterprise SSO (XML-based, older)
- OAuth = Authorization only (API access)
- OIDC = Authentication + Authorization (modern SSO)

---

### 4. Access Control Models

| Model | How It Works | Example | Best For |
|-------|-------------|---------|----------|
| **DAC (Discretionary)** | Owner decides who gets access | Windows file permissions (owner sets sharing) | Flexible environments |
| **MAC (Mandatory)** | System enforces labels/classifications | Top Secret/Secret/Confidential clearances | Military/government |
| **RBAC (Role-Based)** | Access based on job role | "All accountants can access finance folder" | Enterprise (most common) |
| **ABAC (Attribute-Based)** | Access based on multiple attributes | "Allow if user.department=finance AND time=business_hours AND location=office" | Complex, granular needs |
| **Rule-Based** | Access based on predefined rules | Firewall rules, time-based access | Network devices |

**Mnemonic:** **"DAM RAR" = DAC, MAC, RBAC, ABAC, Rule-based**

---

### 5. Privileged Access Management (PAM)

**Problem:** Admin/root accounts are the #1 target for attackers. If compromised, game over.

**PAM Solutions:**
- **Password vaulting** — Store privileged credentials in encrypted vault
- **Just-in-Time (JIT) access** — Grant admin rights only when needed, auto-revoke
- **Session recording** — Record all privileged sessions for audit
- **Privilege elevation** — Standard users request temporary elevation
- **Break-glass accounts** — Emergency access with heavy auditing

**Tools:** CyberArk, BeyondTrust, Thycotic, HashiCorp Vault

---

### 6. Identity Governance

| Concept | Purpose |
|---------|---------|
| **Access Reviews/Certifications** | Regular review of who has access to what (quarterly) |
| **Separation of Duties (SoD)** | No single person controls an entire critical process |
| **Least Privilege** | Users get ONLY the minimum access needed |
| **Need to Know** | Access limited to information required for role |
| **Joiner-Mover-Leaver (JML)** | Lifecycle process for access provisioning/deprovisioning |
| **Orphaned Accounts** | Accounts belonging to former employees (must be disabled) |
| **Service Accounts** | Non-human accounts for applications (audit regularly) |

---

### 7. Federation and SSO

**Federation:** Extending trust between different organizations so users from Org A can access resources in Org B.

**SSO (Single Sign-On):** Authenticate once, access many systems.

**Benefits:** Better user experience, fewer passwords, centralized authentication.
**Risks:** Single point of failure — if SSO is compromised, ALL systems are exposed.

---

### 8. Directory Services

| Service | Description |
|---------|-------------|
| **Active Directory (AD)** | Microsoft's directory for Windows environments |
| **Azure AD / Entra ID** | Cloud-based identity service |
| **LDAP Directories** | Standard protocol for directory queries |
| **Organizational Units (OUs)** | Containers for organizing AD objects |
| **Group Policy Objects (GPOs)** | Push security settings to domain computers |

---

### 9. Common IAM Attacks

| Attack | What It Targets | Detection |
|--------|----------------|-----------|
| **Credential Stuffing** | Reused passwords from breaches | Multiple failed logins from many IPs |
| **Password Spraying** | One password against many accounts | Same password, different users |
| **Kerberoasting** | Service account ticket hashes | Excessive TGS requests |
| **Golden Ticket** | Forged Kerberos TGT | Impossible ticket lifetimes |
| **Pass-the-Hash** | NTLM hash reuse | Lateral movement without password |
| **Privilege Escalation** | Moving from user to admin | Unusual admin activity from standard accounts |

**Splunk Detection Example (Password Spraying):**
```
index=windows EventCode=4625
| stats dc(TargetUserName) as unique_users by IpAddress
| where unique_users > 20
```

---

## SOC L1 Analogy

**Monday Morning Alert:** "10 accounts locked out in the last 5 minutes from a single source IP."

1. Check if source is internal or external
2. If single IP targeting many accounts = **password spraying**
3. Map to MITRE ATT&CK: Credential Access -> Brute Force (T1110.003)
4. Check if any accounts were successfully compromised
5. Block source IP, force password resets for targeted accounts
6. Verify MFA is protecting those accounts

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| IAAA | "I Am Always Accountable" |
| Auth factors | "Know, Have, Are, Where, Do" |
| RADIUS vs TACACS+ | "RADIUS = Remote users, TACACS+ = Telecom admins" |
| RADIUS encryption | "RADIUS = Password only encrypted" |
| TACACS+ encryption | "TACACS+ = Total packet encrypted" |
| Kerberos port | 88 = "Kerberos Keys at 88" |
| LDAP/LDAPS | 389/636 = "3-8-9 naked, 6-3-6 locked" |
| Access models | "DAM RAR" |
| SAML vs OAuth vs OIDC | "SAML=SSO, OAuth=Authorization, OIDC=OAuth+Identity" |
| PAM principle | "Vault the keys, grant just-in-time" |

---

## 5 Practice Questions

### Question 1
A user logs into the corporate portal once and can access email, SharePoint, and the HR system without re-authenticating. Which technology enables this?

A) Multi-Factor Authentication  
B) Single Sign-On (SSO)  
C) Role-Based Access Control  
D) Data Loss Prevention

### Question 2
An organization needs to authenticate network device administrators with full session encryption and separate authorization from authentication. Which protocol is BEST?

A) RADIUS  
B) LDAP  
C) TACACS+  
D) Kerberos

### Question 3
A SOC analyst sees 500 failed login attempts in 10 minutes — all using the same password "Winter2024!" against different user accounts from one IP. Which attack is this?

A) Credential stuffing  
B) Password spraying  
C) Brute force  
D) Rainbow table attack

### Question 4
An organization implements a policy where users can access the finance system ONLY if their department is "Finance," it's during business hours, and they are on the corporate network. Which access control model is this?

A) Discretionary Access Control (DAC)  
B) Mandatory Access Control (MAC)  
C) Role-Based Access Control (RBAC)  
D) Attribute-Based Access Control (ABAC)

### Question 5
A security audit finds 47 active accounts belonging to employees who left the organization over 6 months ago. What is this type of vulnerability called?

A) Privilege escalation  
B) Orphaned accounts  
C) Service account sprawl  
D) Credential stuffing

---

## Answer Key

**Q1: B)** SSO = authenticate once, access multiple systems without re-authenticating.

**Q2: C)** TACACS+ encrypts entire packets AND separates AAA functions (ideal for device admin).

**Q3: B)** Password spraying = one password tried against many accounts (vs. brute force = many passwords against one account).

**Q4: D)** ABAC uses multiple attributes (department, time, location) for access decisions.

**Q5: B)** Orphaned accounts = active accounts belonging to departed employees (major security risk).
