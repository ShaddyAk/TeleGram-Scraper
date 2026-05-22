# Section 26: Identity and Access Management Solutions

## Section Title & Core Concept

**Core Concept:** *Identity and Access Management (IAM)* answers three questions for every system in your enterprise: **Who are you? What are you allowed to do? How do we prove it?** This is the **AAA** triangle — **Authentication**, **Authorization**, **Accounting (Auditing)**. Compromised credentials are the #1 root cause of breaches (over 70% per Verizon DBIR), so the SOC L1 must understand how IAM works *and* the attacks that target it: phishing, password spraying, pass-the-hash, kerberoasting, golden tickets, and OAuth abuse.

---

## Detailed Breakdown

### 1. The AAA Framework — IAM in Three Words

| Term | Question Answered | Example |
|---|---|---|
| **Authentication** | "Are you who you say you are?" | Username + password + MFA token |
| **Authorization** | "What are you allowed to do?" | RBAC group → can read DB, not write |
| **Accounting / Auditing** | "What did you do, and when?" | Logs, SIEM events |

Some texts add a fourth A — **Identification** (claiming an identity, e.g., typing the username) before authentication.

### 2. Identification → Authentication → Authorization (the order matters)

1. **Identification** — claiming an identity ("I'm alice@corp.com").
2. **Authentication** — proving the claim (password, token, biometric).
3. **Authorization** — granting permissions appropriate to that identity.
4. **Accounting** — logging everything for review.

Mix these up on the exam and you'll lose easy points.

### 3. The Five Authentication Factors

| # | Factor | Examples |
|---|---|---|
| 1 | **Something you KNOW** | Password, PIN, security question |
| 2 | **Something you HAVE** | Smartcard, hardware token, phone (TOTP) |
| 3 | **Something you ARE** | Fingerprint, face, iris, voice, gait |
| 4 | **Somewhere you ARE** | GPS, IP geolocation, network |
| 5 | **Something you DO** | Typing rhythm, signature dynamics |

**Multifactor Authentication (MFA)** combines factors from *different* categories. Two passwords ≠ MFA. Password + SMS code = MFA (factor 1 + factor 2). MFA stops the vast majority of credential-stuffing attacks.

#### MFA implementations
- **TOTP** — Time-based One-Time Password (Google Authenticator, Authy). RFC 6238.
- **HOTP** — HMAC-based, counter (less common).
- **Push notification** (Duo, Microsoft Authenticator).
- **Hardware tokens** — YubiKey (FIDO2/WebAuthn), RSA SecurID.
- **SMS** — discouraged (SIM-swap risk) but still common.
- **Biometric** — increasingly built-in (Windows Hello, Touch/Face ID).
- **Passkeys (FIDO2)** — public-key credentials replacing passwords entirely; phishing-resistant.

### 4. Single Sign-On (SSO) and Federation

**SSO** = log in once, access many apps inside one trust domain.
**Federation** = SSO *across* trust domains (your corp Okta logs you into Salesforce).

#### SAML 2.0 (Security Assertion Markup Language)
- XML-based, used heavily in enterprise web SSO.
- Three actors: **User**, **Service Provider (SP)** = the app, **Identity Provider (IdP)** = where you actually authenticate.
- The IdP issues a signed XML **assertion** the SP trusts.

#### OAuth 2.0
- *Authorization* protocol (NOT authentication, by itself).
- Lets app A access resources on app B *on the user's behalf* via an **access token**.
- Roles: Resource Owner, Client, Authorization Server, Resource Server.
- Common flows: **Authorization Code** (with PKCE for SPAs/mobile), **Client Credentials** (server-to-server), **Device Code** (TVs/CLI).

#### OpenID Connect (OIDC)
- An *authentication* layer on top of OAuth 2.0.
- Adds an **ID token** (JWT) that proves who the user is.
- Modern web auth = OIDC + OAuth.

#### Kerberos (the Active Directory backbone)
- Ticket-based, mutual authentication, time-sensitive (clients must be within 5 min of KDC clock).
- **KDC** = Key Distribution Center; runs **AS** (Authentication Service) and **TGS** (Ticket Granting Service).
- Flow: User → AS → **TGT** → present TGT to TGS → **Service Ticket** → present to service.
- Uses port **88/TCP+UDP**.

#### LDAP / LDAPS
- Lightweight Directory Access Protocol — query/maintain directory data (AD, OpenLDAP).
- Ports **389 (LDAP)** / **636 (LDAPS)**.
- Anonymous bind = bad; secure bind + LDAPS recommended.

#### RADIUS / TACACS+ / Diameter
| Protocol | Layer | Port | Encrypts |
|---|---|---|---|
| **RADIUS** | UDP | 1812 (auth) / 1813 (acct) | Password only |
| **TACACS+** | TCP | 49 | Entire packet |
| **Diameter** | TCP/SCTP | 3868 | Yes (IPsec/TLS) |

RADIUS is for network access (Wi-Fi 802.1X, VPN). TACACS+ (Cisco) is for *administrative* access to network devices, separates AAA into 3 messages, encrypts the whole payload — preferred for sensitive admin.

### 5. Access Control Models (the *favorite* exam topic)

| Model | How decisions are made | Real-world example |
|---|---|---|
| **DAC** — Discretionary Access Control | Owner of the resource decides | Linux file `chmod`, Windows file ACLs |
| **MAC** — Mandatory Access Control | System enforces labels (Top Secret, Secret, Confidential, Unclassified); user cannot override | SELinux, military classified systems |
| **RBAC** — Role-Based Access Control | Permissions tied to roles, users assigned to roles | Active Directory groups, AWS IAM roles |
| **ABAC** — Attribute-Based Access Control | Policy evaluates attributes (user, resource, env) | "Doctor in dept=ER may read patient records during shift hours" |
| **RuBAC** — Rule-Based Access Control | Static rules apply to all users | Firewall ACLs, time-of-day restrictions |

**MAC** is the most restrictive (labels are non-negotiable). **DAC** is the most flexible (owner discretion). **RBAC** is the most common in enterprises. **ABAC** is the most expressive (and the future).

### 6. Privileged Access Management (PAM) — the crown-jewel control

Privileged accounts (Domain Admin, root, AWS root, DB sa) are the kingpins attackers seek. PAM solutions (CyberArk, BeyondTrust, Delinea, HashiCorp Boundary):

- **Vault credentials** — humans never see passwords; checked out on demand.
- **Session recording** — every privileged action recorded for forensics.
- **Just-in-Time (JIT)** access — temporary elevation expires automatically.
- **Just-Enough-Administration (JEA)** — limit *which* commands a privileged user can run.
- **MFA + step-up auth** for elevation requests.
- **Rotate** secrets on every checkout.

### 7. Zero Trust (NIST SP 800-207)

Old model: trust the network ("castle and moat"). New model: **"Never trust, always verify."**

Core tenets:
- All resources accessed authentically and authorized continuously.
- Every session evaluated using *user + device + context*.
- Least-privilege, micro-segmentation, encryption everywhere.
- Continuous monitoring & analytics.

Building blocks: **Policy Decision Point (PDP)** + **Policy Enforcement Point (PEP)** + identity provider + device-posture engine + analytics.

### 8. Password Policy Concepts (Modern NIST 800-63B Guidance)

NIST modernized password rules in 2017 (and reaffirmed 2024):
- **Length** ≥ 8 chars (15+ recommended for admins).
- **Allow long passphrases** (up to 64+ chars).
- **No mandatory periodic rotation** unless evidence of compromise.
- **Block known-breached passwords** (HIBP API, internal lists).
- **No composition rules** (don't force special chars).
- **No password hints / security questions**.
- **Allow paste, allow password managers**.
- **MFA required** for privileged access.

### 9. Account Lifecycle / Provisioning

1. **Provision** (onboarding) — create account, assign role.
2. **Modify** — promotions, transfers; remove old roles ("permission creep" if you don't).
3. **Recertify** — periodic access review (quarterly or annually).
4. **Deprovision** (offboarding) — disable on day of departure; delete after retention window.

**SCIM** (System for Cross-domain Identity Management) is the standard for automated provisioning between IdP and apps.

### 10. Common Identity-Based Attacks (must-know)

| Attack | What it does | Defense |
|---|---|---|
| **Password Spraying** | One password vs many usernames (avoids lockouts) | MFA, anomaly detection |
| **Credential Stuffing** | Reused leaked creds replayed against your login | MFA, breached-password block |
| **Brute Force** | Many passwords vs one user | Lockout, MFA |
| **Pass-the-Hash (PtH)** | Steal NTLM hash, replay it | Disable NTLM, Credential Guard, LSA protection |
| **Pass-the-Ticket (PtT)** | Replay Kerberos TGT/ST | Credential Guard, monitor anomalous auth |
| **Kerberoasting** | Request service tickets, crack offline | Strong service-account passwords, AES |
| **AS-REP Roasting** | Target accounts with "no preauth" | Require Kerberos pre-auth |
| **Golden Ticket** | Forged TGT signed with KRBTGT hash | Rotate KRBTGT twice, monitor TGT lifetime |
| **Silver Ticket** | Forged service ticket | Strong service-account passwords |
| **Token Impersonation / Theft** | Steal Windows access token | EDR, restrict SeImpersonatePrivilege |
| **OAuth Consent Phishing** | Trick user to grant token to attacker app | Restrict consent, app review |
| **MFA Fatigue / Push Bombing** | Repeatedly push until user accepts | Number-matching MFA, max-attempt threshold |
| **SIM Swap** | Hijack phone number to receive SMS codes | Move off SMS to TOTP/FIDO2 |

### 11. Identity Governance & Administration (IGA)

- **Access Reviews / Recertification** — managers attest to access annually.
- **Segregation of Duties (SoD)** — no single person can both create and approve a payment.
- **Least Privilege** — minimum perms to do the job.
- **Toxic combinations** — pairs of permissions that together create risk (developer + production deploy).

---

## SOC L1 Analogy

**Splunk alert:** *"User svc-backup logged on from 192.0.2.45 (Russia) at 03:14 UTC, normally logs in only from 10.0.5.0/24 between 06:00–18:00 EST."*

1. You check **Authentication logs** — Event ID 4624 (Windows successful logon), logon type 10 (RDP).
2. **Authorization** — svc-backup has Domain Admin (red flag — should be a low-priv backup operator).
3. **Account context** — service account, last password change 1,400 days ago.
4. You suspect **Kerberoasting** + offline crack: pull Event ID 4769 (Kerberos service ticket request) for svc-backup. You see a request from a workstation an hour before the foreign login.
5. Defense: **disable account immediately**, rotate KRBTGT hash twice (mitigate possible Golden Ticket), enforce MFA on remaining service accounts (or convert to gMSA — group Managed Service Accounts), shorten Kerberos ticket lifetime.
6. Map to MITRE ATT&CK: **T1558.003 (Kerberoasting)** under Credential Access; **T1078 (Valid Accounts)** under Initial Access/Persistence.

That entire workflow — log → auth event → authz check → MITRE mapping → containment — is a textbook IAM-driven incident.

---

## Mnemonics / Cheat Sheet

- **AAA = "Are you?  Allowed?  Audited?"** → **A**uthentication, **A**uthorization, **A**ccounting.
- **5 Auth Factors:** **"Know-Have-Are-Where-Do"** → KHAWD.
- **SAML actors:** **U-SP-IdP** → User, Service Provider, Identity Provider.
- **Kerberos flow:** **"User → AS → TGT → TGS → ST → Service"** → "**A**ll **T**rusted **T**ickets **S**erve **S**afely."
- **RADIUS vs TACACS+:**
  - "**R**ADIUS = **R**egular Network access (Wi-Fi/VPN), UDP 1812, password only"
  - "**T**ACACS+ = **T**otal encryption, **T**CP 49, Cisco admin login"
- **Access Control Models:** **"DAC-MAC-RBAC-ABAC-RuBAC"** → "Discretionary, Mandatory, Role, Attribute, Rule" → mantra "**D**ogs **M**ust **R**arely **A**ttack **Ru**dely."
- **Most restrictive → most flexible:** **MAC > RuBAC > RBAC > ABAC > DAC**.
- **Privileged Access:** **"PAM JEA JIT"** → Privileged Access Mgmt, Just-Enough-Admin, Just-In-Time.
- **Zero Trust mantra:** "**Never trust, always verify**."
- **Pass-the-Hash vs Pass-the-Ticket:** **Hash = NTLM**, **Ticket = Kerberos**.
- **Golden Ticket** = forged **TGT** (KRBTGT key); **Silver Ticket** = forged **Service Ticket** (service account key).

---

## 5 Practice Questions

**Q1.** A help-desk technician resets a user's password and provides it over the phone. The user enters it and is then prompted for a TOTP code from their authenticator app. Which combination of factors is in use?
A. Two factors of "something you know"
B. Something you know + something you have
C. Something you have + somewhere you are
D. Something you are + something you do

**Q2.** A SOC analyst sees thousands of Kerberos service-ticket requests (Event ID 4769) for various SPNs originating from a single workstation, each with encryption type RC4-HMAC. The tickets are not actually used to authenticate to the services. Which attack is MOST likely in progress?
A. Pass-the-Hash
B. Kerberoasting
C. Golden Ticket forgery
D. Password spraying

**Q3.** An organization wants to enforce that only doctors in the Emergency Department can access a patient's record, and only during their assigned shift. Which access-control model is BEST suited?
A. DAC
B. MAC
C. RBAC
D. ABAC

**Q4.** Which protocol pair is the modern, standard combination for federated identity in modern web and mobile apps?
A. RADIUS + Diameter
B. SAML 1.1 + Kerberos
C. OAuth 2.0 + OpenID Connect
D. TACACS+ + LDAP

**Q5.** A SOC analyst is asked to recommend a control that PREVENTS forged Kerberos tickets from being trusted by Active Directory after a compromise. Which mitigation BEST addresses this?
A. Reset every user's password
B. Reset the KRBTGT account password twice
C. Disable LDAP signing
D. Increase Kerberos ticket lifetime to 24 hours

---

### Answer Key & Detailed Explanations

**Q1 — B. Something you know + something you have.**
The password = something you know (factor 1). The TOTP from an authenticator app = something you have (factor 2 — the phone running the app holds the seed). Two passwords (A) are the same factor and therefore *not* MFA. Geolocation (C) and biometrics/dynamics (D) are not present here.

**Q2 — B. Kerberoasting.**
Kerberoasting works by requesting service tickets (Event ID 4769) for accounts with SPNs, harvesting the encrypted blob, and cracking it offline — the attacker never authenticates to the actual service. RC4-HMAC encryption is a strong indicator (RC4 is offline-crackable; AES-256 is much harder). Pass-the-Hash (A) involves NTLM, not Kerberos. Golden Ticket (C) forges a TGT, generating Event ID 4768 anomalies. Password spraying (D) targets logon endpoints, not Kerberos service tickets.

**Q3 — D. ABAC.**
ABAC evaluates *attributes* — user role (doctor), department (ER), resource type (patient record), and environment (shift time). RBAC alone (C) cannot enforce time-of-day or context. DAC (A) lets the resource owner decide — wrong for healthcare compliance. MAC (B) uses static labels and could not encode shift-based logic.

**Q4 — C. OAuth 2.0 + OpenID Connect.**
OAuth 2.0 provides *delegated authorization* via access tokens; OpenID Connect adds an *authentication* layer (ID token). Together they are the modern standard for web/mobile federated login. SAML 2.0 is still common for enterprise web SSO, but the answer pairs SAML 1.1 with Kerberos (B), which is not the modern standard. RADIUS/Diameter (A) handle network access, not federation. TACACS+/LDAP (D) handle device admin and directory queries.

**Q5 — B. Reset the KRBTGT account password twice.**
A Golden Ticket is a forged TGT signed with the KRBTGT account's hash. Resetting KRBTGT *twice* (with at least the replication latency between resets) invalidates all existing TGTs derived from old keys. Resetting all user passwords (A) won't matter because the attacker can forge any user. Disabling LDAP signing (C) makes things *worse*. Longer ticket lifetime (D) extends the attacker's window — exactly the wrong direction.

---

> **Section 26 takeaway for the exam:** The IAM portion of CySA+ is dense — memorize the 5 factors, the 5 access-control models in order of restrictiveness, the Kerberos flow + ports (88), the difference between SAML/OAuth/OIDC, and the credential-attack family (PtH, Kerberoasting, Golden/Silver Ticket). MFA and PAM are the silver-bullet controls — when in doubt, pick the answer that adds *another* factor or rotates *privileged* secrets.
