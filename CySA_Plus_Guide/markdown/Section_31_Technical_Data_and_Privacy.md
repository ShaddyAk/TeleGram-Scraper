# Section 31: Technical Data and Privacy

## Section Title & Core Concept

**Core Concept:** If Section 30 was the *paperwork*, this section is the *engineering*. Technical privacy controls **convert classification labels into enforceable code** — encryption, hashing, PKI, DLP, tokenization, masking, IRM, secret managers, and rights management. The CySA+ exam loves to mix terminology — "*tokenization vs hashing vs encryption,*" "*symmetric vs asymmetric,*" "*at-rest vs in-transit vs in-use*." Get those distinctions cold and you'll bank a dozen easy points.

---

## Detailed Breakdown

### 1. The Three Data States (always tested)

| State | Definition | Typical Control |
|---|---|---|
| **At Rest** | Stored on disk / DB / object storage | FDE, TDE, S3 SSE, BitLocker, LUKS |
| **In Transit / In Motion** | Moving across a network | TLS, IPsec, SSH, VPN |
| **In Use / In Processing** | Loaded into RAM, being computed | TEE (SGX/SEV), homomorphic encryption, confidential computing |

Encrypt **all three** for true defense in depth.

### 2. Cryptography 101

#### A. Symmetric (Secret Key)
Same key encrypts and decrypts. Fast, used for bulk data.

| Algorithm | Key sizes | Status |
|---|---|---|
| **AES** (Rijndael) | 128 / 192 / 256 | **Standard** (NIST FIPS 197) |
| **3DES** | 168 (effective 112) | **Deprecated** (NIST disallowed Dec 2023) |
| **DES** | 56 | **Broken** |
| **ChaCha20** | 256 | Modern stream cipher (TLS 1.3) |
| **Blowfish / Twofish** | up to 448 | Older, niche |
| **RC4** | variable | **Broken**, banned |

**AES Modes** (very testable):
- **ECB** — never use; identical blocks → identical ciphertext (penguin photo memes).
- **CBC** — chains blocks with IV; vulnerable if IV reused.
- **CTR** — turns block cipher into stream; supports parallelism.
- **GCM** — CTR + GMAC = **Authenticated Encryption with Associated Data (AEAD)**, the modern default.
- **CCM** — used in Wi-Fi (WPA2/3 CCMP).

#### B. Asymmetric (Public Key)
Public key encrypts / verifies; private key decrypts / signs.

| Algorithm | Use | Notes |
|---|---|---|
| **RSA** | Encryption + signatures | 2048-bit min, 3072 recommended |
| **DSA / DSS** | Signatures only | Older |
| **Diffie-Hellman (DH)** | Key exchange | Vulnerable to MITM without auth |
| **Elliptic-Curve (ECC)** | Encryption, signing, key exchange | Smaller keys, same strength (256-bit ECC ≈ 3072 RSA) |
| **EdDSA / Ed25519** | Signatures | Modern |
| **Post-Quantum (NIST 2024)** | ML-KEM (formerly Kyber), ML-DSA (Dilithium), SLH-DSA (SPHINCS+), FN-DSA (Falcon) | Hybrid rollout in progress |

#### C. Hybrid Cryptography
- Asymmetric exchanges/derives a session key → symmetric encrypts the bulk traffic. Used in **TLS, S/MIME, PGP**.

### 3. Hashing & Message Authentication

Hash = one-way fingerprint. Used for integrity, password storage, deduplication.

| Algorithm | Output bits | Status |
|---|---|---|
| **MD5** | 128 | **Broken**, only for non-security checksums |
| **SHA-1** | 160 | **Broken** for collision resistance |
| **SHA-2 (SHA-256/384/512)** | 256+ | Current standard |
| **SHA-3 / Keccak** | variable | Alternative to SHA-2 |
| **BLAKE2 / BLAKE3** | variable | Fast modern hashes |

**Password Hashing (purpose-built, slow)**:
- **bcrypt**, **scrypt**, **Argon2 (winner of PHC, 2015)**, **PBKDF2**.
- Always use a **salt** (per-user random) and ideally a **pepper** (server-wide secret).

**Message Authentication Code (MAC)**:
- **HMAC-SHA256** — proves *integrity + authenticity* (key + hash).
- **CMAC**, **GMAC** — block-cipher-based MACs.

**Digital Signatures** = hash → encrypt with sender's *private* key → recipient verifies with sender's *public* key. Provides integrity + authenticity + non-repudiation.

### 4. Public Key Infrastructure (PKI)

Hierarchical trust system that binds a public key to an identity.

#### Components
- **Root CA** — top of trust, kept offline.
- **Intermediate / Issuing CA** — day-to-day issuer.
- **Registration Authority (RA)** — verifies identity before issuance.
- **Certificate Repository** — published cert directory.
- **Certificate Revocation List (CRL)** — periodically updated revocation list.
- **OCSP (Online Certificate Status Protocol)** — real-time revocation check.
- **OCSP Stapling** — server presents a fresh OCSP response to avoid client polling.
- **Certificate Transparency (CT) Logs** — public ledgers of issued certs.

#### X.509 Certificate Fields (must recognize)
- Subject (CN, O, OU, C)
- Issuer
- Validity (Not Before / Not After)
- Public Key
- Serial Number
- Subject Alternative Name (**SAN**) — modern multi-host support
- Extensions: Key Usage, Extended Key Usage (e.g., serverAuth, clientAuth, codeSigning)
- Signature Algorithm + signature

#### Certificate Types
- **DV (Domain Validated)** — fastest, weakest assurance.
- **OV (Organization Validated)**.
- **EV (Extended Validation)** — most assurance, slow.
- **Wildcard** — `*.example.com`.
- **SAN / Multi-domain**.
- **Self-signed** — internal only, not trusted publicly.
- **Code-signing** certificates — sign software binaries.

#### Lifecycle
**Enrollment → Issuance → Distribution → Use → Renewal → Revocation → Destruction.**

#### Common Cert Issues You'll Triage
- Expired certificate (NetCraft outage symptoms).
- Hostname mismatch (CN/SAN).
- Self-signed accepted by client.
- Weak algorithm (SHA-1, MD5 signature).
- Untrusted root.
- Missing intermediate / chain incomplete.
- Revocation not checked.

### 5. TLS — The Workhorse Protocol

- **TLS 1.2** — still acceptable.
- **TLS 1.3** — current standard (RFC 8446), simplified handshake (1-RTT, 0-RTT optional), removed ECB/RSA-key-exchange/RC4/3DES/SHA-1.
- **SSL 2/3 / TLS 1.0 / 1.1** — **disabled**.
- **Perfect Forward Secrecy (PFS)** via DHE / ECDHE so past sessions stay safe even if private key leaks later.
- **Mutual TLS (mTLS)** — both sides present certs; common in service-mesh / zero-trust.

### 6. Encryption At Rest — Where it lives

| Layer | Tech |
|---|---|
| **Full Disk Encryption (FDE)** | BitLocker, FileVault, LUKS, dm-crypt |
| **File / Folder** | EFS, eCryptfs |
| **Self-Encrypting Drive (SED)** | Hardware AES, Opal 2.0 |
| **Database Transparent Data Encryption (TDE)** | SQL Server, Oracle, MySQL InnoDB |
| **Field / Column-level / FLE** | Application-tier; CSE, Always Encrypted (SQL Server), MongoDB CSFLE |
| **Cloud Object Storage** | SSE-S3, SSE-KMS, SSE-C, customer-managed keys |
| **Backup encryption** | tape encryption, Veeam encrypted jobs |

**Key encryption hierarchy**: **DEK (Data Encryption Key)** is encrypted by a **KEK (Key Encryption Key)** that lives in an HSM/KMS. Rotating the KEK doesn't require re-encrypting all data — just the wrapped DEKs. (Envelope encryption.)

### 7. Key Management Best Practices

- **Generate** with sufficient entropy (FIPS-validated CSPRNG).
- **Store** in HSM / KMS / Key Vault.
- **Rotate** on schedule (annually, or after compromise).
- **Separate roles**: key custodian vs system admin vs auditor.
- **Split knowledge / dual control** for highly sensitive keys (M-of-N).
- **Escrow / Recovery** options for legal/regulatory needs.
- **Destroy** old keys via cryptographic erasure.

KMS examples: AWS KMS, Azure Key Vault, Google Cloud KMS, HashiCorp Vault.

### 8. Secrets Management (developer-focused)

- Store API keys, DB passwords, certs in dedicated tools — **HashiCorp Vault**, **AWS Secrets Manager**, **Azure Key Vault**, **CyberArk Conjur**, **Doppler**.
- Never check secrets into Git. Tools: **truffleHog, Gitleaks, GitHub secret scanning, Detect-Secrets**.
- Use **short-lived credentials** (STS, OIDC for CI/CD).
- Inject secrets via env/sidecar at runtime; rotate automatically.

### 9. Data Loss Prevention (DLP)

DLP inspects data and *enforces* policy at boundaries.

- **Network DLP** — gateway sniffing/SMTP/HTTPS proxy.
- **Endpoint DLP** — agent on workstations (USB block, copy/paste, screenshot).
- **Cloud DLP / CASB** — inline + API for SaaS (Microsoft Purview, Netskope, Symantec).
- **Storage / Discovery DLP** — scan file shares.

Detection methods:
- **Pattern / Regex** (credit-card numbers, SSN).
- **Exact Data Match (EDM)** — hashes of known PII rows.
- **Document Fingerprinting** — partial-match templates.
- **Machine Learning classifiers**.

Enforcement actions: monitor, alert, block, quarantine, encrypt, redact, watermark.

### 10. Tokenization, Masking, Anonymization (precise distinctions)

| Term | What it does | Reversible? |
|---|---|---|
| **Encryption** | Cipher → ciphertext with key | Yes (with key) |
| **Tokenization** | Replaces data with random token via vault | Yes (via lookup) |
| **Hashing** | One-way fingerprint | No |
| **Masking** | Hide part (e.g., `xxxx-xxxx-xxxx-1234`) | Static or dynamic; usually irreversible at view-time |
| **Anonymization** | Strip identifiers permanently | No |
| **Pseudonymization** | Replace identifiers with pseudonyms | Yes (with mapping) |
| **Format-Preserving Encryption (FPE)** | Cipher that keeps format | Yes |

Used by:
- **PCI** — tokenization to remove PAN from scope.
- **Healthcare** — Safe Harbor de-identification.
- **Test environments** — masked production data.

### 11. Email & Messaging Security

- **S/MIME** — X.509 certs in mail clients; signing + encryption for SMTP.
- **PGP / OpenPGP / GnuPG** — web-of-trust model.
- **DKIM / DMARC / SPF** — email authentication chain (Section 33).
- **TLS for SMTP** (StartTLS) and **MTA-STS / DANE** for stricter delivery.
- **End-to-end encryption** in messaging — Signal Protocol, MLS (Messaging Layer Security RFC 9420).

### 12. Digital Rights Management (DRM) / Information Rights Management (IRM)

- Encrypt + license a document so only authorized recipients can open it.
- Tools: **Microsoft Purview Information Protection (formerly AIP)**, **Azure RMS**, **Adobe LiveCycle**, **Vera**.
- Controls: open, edit, copy, print, expire, watermark, revoke even after distribution.
- Supports labels: *Public, Confidential, Highly Confidential, Restricted*.

### 13. Steganography & Covert Channels

- **Steganography** — hide data inside media (image LSB, audio).
- **Covert channels** — leak data via timing, packet sizes, ICMP, DNS tunnels.
- Defenders: anomaly detection, payload entropy analysis, DNS query inspection.

### 14. Quantum & Post-Quantum (rapidly emerging)

- **Shor's algorithm** breaks RSA/ECC if a large quantum computer exists.
- **Grover's algorithm** halves symmetric strength → use AES-256 to be safe.
- **Harvest-Now-Decrypt-Later** is the immediate threat: adversaries store encrypted data today to decrypt with quantum later.
- **Crypto agility** — design systems so algorithms can be swapped.
- 2024 NIST PQC standards: **ML-KEM** (key encapsulation), **ML-DSA** & **SLH-DSA** (signatures).

---

## SOC L1 Analogy

A user emails a `customers.csv` to a personal Gmail account. **Microsoft Purview DLP** in your **Splunk** feed fires:

> *"Email contained 1,432 records matching the credit-card regex; sensitivity label = Confidential — PII; action = blocked + alert."*

1. You verify the **classification label** was applied (Section 30 paperwork).
2. You inspect the **DLP rule** — it matched a Luhn-validated CC pattern + EDM hash.
3. You confirm whether the file should have been **tokenized** in source — clearly it wasn't.
4. **Wireshark / proxy logs** show the file *would* have crossed the egress unencrypted at the application layer (TLS handshake aside, the payload was still PAN-equivalent data).
5. Containment: revoke any sent copy via **IRM revoke**, alert the user's manager, kick off training, and add a follow-up recommendation to **tokenize the customer table at rest** so future leaks expose only tokens.
6. MITRE: **T1567 (Exfiltration Over Web Service)**.

The whole chain — classification → DLP → tokenization — is the technical privacy stack from this section.

---

## Mnemonics / Cheat Sheet

- **3 data states:** **"Rest, Motion, Use"** → "**RMU = Real Money Used**."
- **Symmetric speed-demons:** **AES-128/192/256, ChaCha20**. Avoid **DES, 3DES, RC4**.
- **AES modes ranking:** **GCM > CTR > CBC > ECB** ("**G**reat, **C**ool, **C**hained, **E**rrors").
- **Hybrid crypto:** "**Asymmetric exchanges → Symmetric protects**."
- **Password hashing:** **"BSAP"** → **B**crypt, **S**crypt, **A**rgon2, **P**BKDF2.
- **Hash strength tier:** **SHA-2/3 ≫ SHA-1 (broken) ≫ MD5 (broken)**.
- **PKI revocation duo:** **CRL = list, OCSP = on-demand**.
- **PFS algorithms:** **DHE / ECDHE** (the "**E**" = ephemeral).
- **TLS versions allowed:** **1.2 + 1.3 only**.
- **DLP states:** **"At Rest / In Motion / In Use"** = same RMU.
- **Tokenization vs Encryption:** "**Token = vault lookup, Encryption = key math**."
- **DEK / KEK envelope:** "**DEK protects data, KEK protects DEK**."
- **PQC NIST winners (2024):** **ML-KEM, ML-DSA, SLH-DSA, FN-DSA**.

---

## 5 Practice Questions

**Q1.** A SOC engineer is reviewing a web server's TLS configuration. Which combination represents the BEST practice for modern deployments?
A. TLS 1.0 + RSA key exchange + AES-CBC
B. TLS 1.2 + ECDHE + AES-GCM, with TLS 1.3 enabled
C. SSL 3.0 + 3DES + SHA-1
D. TLS 1.3 only, with RC4 cipher suite

**Q2.** A retail organization wants to remove primary account numbers (PANs) from its analytics database to reduce PCI DSS scope while preserving the ability to perform analytics on individual records. Which technique BEST fits the requirement?
A. SHA-256 hashing
B. Tokenization with a secure vault mapping
C. Symmetric encryption with the same key shared to all users
D. Plaintext storage with stricter ACLs

**Q3.** Which is the BEST description of envelope encryption used by cloud KMS services?
A. Encrypting the same data twice with the same key
B. A Data Encryption Key (DEK) encrypts data and is itself encrypted by a Key Encryption Key (KEK) stored in an HSM/KMS
C. Wrapping symmetric data inside an asymmetric certificate request
D. Replacing data with a random token via vault lookup

**Q4.** A SOC analyst notices that a password database stores user passwords as raw SHA-1 hashes with no salt. Which mitigation is MOST appropriate?
A. Move to MD5 with a global pepper
B. Switch to a slow, salted password-hashing algorithm such as Argon2id or bcrypt
C. Encrypt the SHA-1 hashes with AES-128-ECB
D. Truncate the SHA-1 hashes to 80 bits to save space

**Q5.** Which combination of services provides revocation status for X.509 certificates?
A. CRL and OCSP (with OCSP stapling)
B. SAN and CN
C. DKIM and SPF
D. KDC and TGS

---

### Answer Key & Detailed Explanations

**Q1 — B. TLS 1.2 + ECDHE + AES-GCM, with TLS 1.3 enabled.**
Modern best practice is to enable both TLS 1.2 (with ECDHE for forward secrecy and AES-GCM AEAD ciphers) and TLS 1.3. (A) uses deprecated TLS 1.0 and CBC. (C) is fully deprecated/broken. (D) — RC4 is banned and never appears in TLS 1.3 anyway.

**Q2 — B. Tokenization with a secure vault mapping.**
Tokenization replaces the PAN with a non-sensitive token while preserving referential integrity for analytics. PCI DSS explicitly allows tokenization to *de-scope* environments. SHA-256 (A) destroys reversibility but also destroys analytics utility for non-trivial joins and is unsuitable when the original PAN must occasionally be retrievable. (C) — sharing one key broadly is poor key hygiene. (D) — plaintext keeps data fully in PCI scope.

**Q3 — B. A Data Encryption Key (DEK) encrypts data and is itself encrypted by a Key Encryption Key (KEK) stored in an HSM/KMS.**
Envelope encryption is the foundational pattern in AWS KMS, Azure Key Vault, and GCP KMS. Rotating KEKs doesn't require re-encrypting all data — only re-wrapping DEKs. (A) is double-encryption, not envelope. (C) is incorrect terminology. (D) is tokenization, not envelope encryption.

**Q4 — B. Switch to a slow, salted password-hashing algorithm such as Argon2id or bcrypt.**
SHA-1 is fast, broken for collision resistance, and unsalted, making rainbow-table and brute-force attacks trivial. Argon2id (PHC winner) and bcrypt are *purpose-built* slow hashes with built-in salts. MD5 (A) is even worse. AES-ECB (C) is reversible (an attacker who steals the key has every password) and ECB is the worst mode. Truncation (D) reduces security further.

**Q5 — A. CRL and OCSP (with OCSP stapling).**
Both are PKI revocation mechanisms — CRL is a periodically published list, OCSP is real-time, and stapling allows a server to attach a fresh OCSP response to its TLS handshake. SAN/CN (B) are identity fields. DKIM/SPF (C) are email authentication. KDC/TGS (D) are Kerberos components.

---

> **Section 31 takeaway for the exam:** Lock in **AES-GCM, TLS 1.3, ECDHE, Argon2/bcrypt, CRL/OCSP, envelope encryption, and tokenization vs hashing vs encryption**. For any "best practice" question, the correct answer is almost always *the most modern, AEAD-capable, salt-and-rotate, key-vaulted* option. When in doubt: **encrypt at rest, in transit, and in use.**
