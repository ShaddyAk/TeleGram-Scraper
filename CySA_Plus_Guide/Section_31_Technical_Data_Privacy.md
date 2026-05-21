# Section 31: Technical Data and Privacy Controls

---

## Core Concept

Technical data and privacy controls are the **technology-based mechanisms** that enforce data protection — encryption, masking, tokenization, DLP systems, and access controls that actively prevent unauthorized data exposure. These are the tools that make privacy policies enforceable.

**ELI5:** Non-technical controls (Section 30) are the RULES. Technical controls (this section) are the LOCKS, CAMERAS, and ALARMS that enforce those rules automatically.

---

## Detailed Breakdown

### 1. Data States and Protection Requirements

| Data State | Description | Protection Method |
|-----------|-------------|-------------------|
| **Data at Rest** | Stored on disk, database, backup | Encryption (AES-256), access controls, FDE |
| **Data in Transit** | Moving across a network | TLS 1.3, VPN (IPSec/WireGuard), encrypted protocols |
| **Data in Use/Processing** | Being processed in memory | Hardware enclaves (SGX), homomorphic encryption (emerging) |

**Key Rule:** Data must be protected in ALL THREE states.

---

### 2. Encryption Technologies

#### Symmetric Encryption (same key encrypts and decrypts):

| Algorithm | Key Size | Status | Use Case |
|-----------|----------|--------|----------|
| **AES-128** | 128-bit | Approved | General purpose |
| **AES-256** | 256-bit | Approved (strongest) | Classified data, best practice |
| **3DES** | 168-bit | Deprecated | Legacy only (being phased out) |
| **DES** | 56-bit | Broken | Never use |
| **RC4** | Variable | Broken | Never use |
| **ChaCha20** | 256-bit | Approved | Mobile/performance-sensitive |

#### Asymmetric Encryption (public/private key pair):

| Algorithm | Use Case | Status |
|-----------|----------|--------|
| **RSA** | Key exchange, digital signatures | Approved (2048-bit minimum) |
| **ECC** | Same as RSA with smaller keys | Approved (faster, smaller) |
| **Diffie-Hellman** | Key exchange | Approved |
| **DSA** | Digital signatures | Being deprecated |

#### Hashing (one-way, no decryption):

| Algorithm | Output | Status |
|-----------|--------|--------|
| **MD5** | 128-bit | Broken (collisions found) |
| **SHA-1** | 160-bit | Deprecated (collisions found) |
| **SHA-256** | 256-bit | Approved |
| **SHA-3** | Variable | Approved (newest) |
| **bcrypt/scrypt/Argon2** | Variable | Recommended for passwords |

---

### 3. Data Loss Prevention (DLP)

**What is DLP?** Technology that detects and prevents unauthorized transmission of sensitive data.

**DLP Deployment Points:**

| Location | What It Monitors |
|----------|-----------------|
| **Network DLP** | Email, web uploads, file transfers crossing network boundaries |
| **Endpoint DLP** | USB copies, print jobs, screen captures, local file moves |
| **Cloud DLP** | Cloud storage uploads, SaaS application data sharing |
| **Email DLP** | Outbound email content and attachments |

**DLP Detection Methods:**

| Method | How It Works | Example |
|--------|-------------|---------|
| **Pattern Matching (Regex)** | Matches data patterns | Credit card numbers (4 groups of 4 digits) |
| **Exact Data Match** | Compares against known sensitive database | Specific customer SSNs from a database |
| **Document Fingerprinting** | Creates hash signature of sensitive documents | Detects when a specific confidential doc is shared |
| **Machine Learning** | Learns patterns of sensitive vs. non-sensitive data | Classifies unknown documents |
| **Keyword/Dictionary** | Matches specific words/phrases | "Confidential," "Trade Secret" |

**DLP Actions:**
- **Monitor/Alert** — Log and notify but allow
- **Block** — Prevent the transfer
- **Quarantine** — Hold for review
- **Encrypt** — Force encryption before allowing
- **Notify User** — Warn user they're about to violate policy

---

### 4. Data Masking and Obfuscation

| Technique | How It Works | Use Case | Reversible? |
|-----------|-------------|----------|-------------|
| **Data Masking** | Replace sensitive data with fake but realistic data | Test/dev environments | No |
| **Tokenization** | Replace data with random token; original stored in secure vault | Payment processing (PCI-DSS) | Yes (with vault) |
| **Anonymization** | Remove ALL identifying information irreversibly | Research datasets, analytics | No |
| **Pseudonymization** | Replace identifiers with pseudonyms (mapping exists) | GDPR compliance | Yes (with mapping) |
| **Redaction** | Black out/remove sensitive portions | Document sharing | No |
| **Truncation** | Show only partial data | "****-****-****-4242" | No |

**Key Distinctions:**
- **Tokenization** = Original data still exists in a vault (reversible with authorization)
- **Anonymization** = Original data relationship is permanently destroyed
- **Pseudonymization** = GDPR-specific; still considered personal data because it CAN be reversed

---

### 5. Data Rights Management (DRM/IRM)

**Information Rights Management (IRM):** Technology that controls what users can DO with data after they receive it.

**Controls:**
- Prevent copying/printing
- Prevent forwarding emails
- Set expiration dates on documents
- Revoke access remotely
- Watermark documents
- Track who opened what

**Tools:** Microsoft Purview Information Protection, Adobe DRM, Vera

---

### 6. Database Security

| Control | Purpose |
|---------|---------|
| **Encryption at rest** | TDE (Transparent Data Encryption) |
| **Column-level encryption** | Encrypt specific sensitive columns (SSN, CC#) |
| **Row-level security** | Users see only rows they're authorized for |
| **Database Activity Monitoring (DAM)** | Watch all queries in real-time |
| **Data masking (dynamic)** | Show masked data to unauthorized users in real-time |
| **Stored procedure access** | Users interact through procedures, not direct queries |
| **Audit logging** | Record all data access and modifications |
| **Principle of least privilege** | Minimal DB permissions per user/application |

---

### 7. Certificate Management and PKI

**Public Key Infrastructure (PKI):** The framework for managing digital certificates and encryption keys.

**Components:**
- **CA (Certificate Authority)** — Issues and signs certificates
- **RA (Registration Authority)** — Verifies identity before CA issues cert
- **CRL (Certificate Revocation List)** — List of revoked certificates
- **OCSP (Online Certificate Status Protocol)** — Real-time certificate validity check
- **Certificate Store** — Where certificates are stored locally

**Certificate Lifecycle:**
```
Request -> Validate -> Issue -> Use -> Renew/Revoke -> Expire
```

**Common Issues:**
- Expired certificates (service outages)
- Self-signed certificates (no trust chain)
- Weak algorithms (SHA-1, 1024-bit RSA)
- Certificate pinning bypass

---

### 8. Key Management

| Best Practice | Description |
|--------------|-------------|
| **Separation of duties** | Key custodians shouldn't be key users |
| **Key rotation** | Change keys periodically (annually typical) |
| **Secure storage** | HSM or encrypted key vault |
| **Key escrow** | Backup copies for business continuity |
| **Key destruction** | Securely destroy when no longer needed |
| **Algorithm agility** | Ability to change algorithms when old ones break |

---

### 9. Secure Data Disposal

| Method | For | Assurance Level |
|--------|-----|-----------------|
| **Overwrite (Clear)** | HDDs | Basic |
| **Cryptographic Erase** | SEDs, SSDs | High (destroy key = destroy data) |
| **Degaussing** | Magnetic media (HDDs, tapes) | High |
| **Physical Destruction** | Any media (highest assurance) | Maximum |

**SSD Challenge:** Traditional overwriting doesn't work reliably on SSDs due to wear leveling. Cryptographic erase is the recommended method.

---

### 10. Network-Based Data Protection

| Technology | Function |
|-----------|----------|
| **TLS 1.3** | Encrypts web/application traffic |
| **IPSec VPN** | Encrypted site-to-site or remote access tunnels |
| **SSH** | Encrypted remote administration |
| **SFTP** | Encrypted file transfers |
| **S/MIME** | Encrypted/signed email |
| **DNSSEC** | Ensures DNS integrity (not confidentiality) |
| **HTTPS Inspection** | Decrypt and inspect TLS traffic for threats (controversial) |

---

## SOC L1 Analogy

**Scenario:** DLP alert fires — "Employee attempted to upload 500MB file containing credit card numbers to personal Google Drive."

Your workflow:
1. **Verify DLP alert details:** What pattern was matched? (Credit card regex)
2. **Identify the user:** Who and what department?
3. **Assess intent:** Malicious exfiltration or innocent mistake?
4. **Check context:** Is this user authorized for PCI data? Does their role require it?
5. **Was it blocked or just alerted?** (Determines urgency)
6. **Document and escalate** per incident response procedure
7. **Preserve evidence** for potential investigation

In Splunk:
```
index=dlp action=block policy_name="PCI*"
| stats count by user, dest_url, file_name
| sort -count
```

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| Data states | "REST-TRANSIT-USE = Stored, Moving, Processing" |
| AES key sizes | "128=good, 256=gold standard" |
| Broken algorithms | "MD5, SHA-1, DES, RC4 = DEAD" |
| Hashing vs Encryption | "Hashing = one-way (verify), Encryption = two-way (protect)" |
| DLP locations | "Network, Endpoint, Cloud, Email = NECE" |
| Tokenization vs Masking | "Token=Reversible with vault, Mask=Gone forever" |
| Anonymization vs Pseudonymization | "Anon=Irreversible, Pseudo=Reversible (still personal data under GDPR)" |
| Certificate lifecycle | "RVIU-RE" = Request, Validate, Issue, Use, Renew/Revoke, Expire |
| SSD disposal | "Can't overwrite SSDs — crypto erase instead" |
| PKI components | "CaRa CRL OCSP" = CA issues, RA verifies, CRL/OCSP check status |

---

## 5 Practice Questions

### Question 1
An organization processes credit card payments and needs to protect stored cardholder data while maintaining the ability to retrieve the original values for authorized users. Which technique is MOST appropriate?

A) Data masking  
B) Anonymization  
C) Tokenization  
D) Truncation

### Question 2
A DLP system detects an employee emailing a spreadsheet containing 10,000 Social Security numbers to an external address. The policy is configured to "block and notify." What happens?

A) The email is sent and a log entry is created  
B) The email is blocked from sending and both the user and security team are notified  
C) The email is encrypted and then sent  
D) The employee's account is automatically disabled

### Question 3
An organization needs to share a medical research dataset publicly while ensuring individual patients can NEVER be re-identified. Which technique should be applied?

A) Pseudonymization  
B) Tokenization  
C) Anonymization  
D) Dynamic data masking

### Question 4
A security audit finds that the organization's SSL certificates use SHA-1 for signing and 1024-bit RSA keys. What is the MOST appropriate recommendation?

A) No action needed — these are industry standard  
B) Upgrade to SHA-256 signatures and minimum 2048-bit RSA keys  
C) Switch from RSA to DES encryption  
D) Disable all certificates and use unencrypted HTTP

### Question 5
An organization wants to securely dispose of SSDs that contained classified data. Why is traditional multi-pass overwriting NOT reliable for SSDs?

A) SSDs don't support write operations  
B) SSD wear-leveling algorithms may preserve data in cells that appear overwritten  
C) SSDs automatically encrypt all data  
D) Multi-pass overwriting damages SSD hardware

---

## Answer Key

**Q1: C)** Tokenization replaces sensitive data with tokens while storing originals in a secure vault — reversible for authorized users, meets PCI-DSS.

**Q2: B)** "Block and notify" = email is prevented from sending + notifications go to user and security team.

**Q3: C)** Anonymization permanently removes all identifying information — cannot be reversed, making re-identification impossible.

**Q4: B)** SHA-1 is deprecated (collision attacks proven) and 1024-bit RSA is too weak. Industry standard is SHA-256 + 2048-bit minimum.

**Q5: B)** SSD wear-leveling spreads writes across cells — traditional overwriting may not reach all copies of data. Cryptographic erase is the proper method.
