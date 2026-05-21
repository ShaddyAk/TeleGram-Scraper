# Section 28: Hardware Assurance Best Practices

---

## Core Concept

Hardware assurance ensures that the physical components of your IT infrastructure — from processors to firmware to supply chains — are trustworthy, untampered, and operating as intended. Software security means nothing if the hardware underneath is compromised.

**ELI5:** You can have the best lock on your door, but if someone replaced the door itself with cardboard, the lock is useless. Hardware assurance makes sure the "door" (hardware) is genuine and strong.

---

## Detailed Breakdown

### 1. Why Hardware Security Matters

| Threat | Impact | Example |
|--------|--------|---------|
| **Supply chain tampering** | Backdoors installed at manufacturing | Modified chips intercepted during shipping |
| **Firmware rootkits** | Persist below OS (survive reformats) | UEFI bootkits |
| **Counterfeit components** | Unreliable, possible backdoors | Fake Cisco routers on the market |
| **Hardware keyloggers** | Capture every keystroke | USB device between keyboard and computer |
| **Evil maid attacks** | Physical access exploitation | Booting from USB to install malware |

---

### 2. Hardware Root of Trust

**Definition:** A trusted foundational component (usually a chip) that the rest of the system's security is built upon. If this root is trustworthy, everything built on top can be verified.

**Components:**

| Component | Purpose |
|-----------|---------|
| **TPM (Trusted Platform Module)** | Cryptographic chip for key storage, measured boot, attestation |
| **HSM (Hardware Security Module)** | Dedicated crypto processor for key management (enterprise-grade) |
| **Secure Boot** | Ensures only signed/trusted code runs at startup |
| **UEFI** | Modern firmware interface replacing BIOS (supports Secure Boot) |
| **Measured Boot** | Records hash of each boot component for later verification |

---

### 3. TPM (Trusted Platform Module)

**ELI5:** TPM is a tamper-resistant safe built into your computer that stores encryption keys and can verify that your computer hasn't been tampered with.

**Key Functions:**
- **Secure key storage** — Private keys never leave the chip
- **Platform integrity** — Verifies boot process hasn't been altered
- **BitLocker support** — Stores disk encryption keys
- **Attestation** — Proves to remote parties that system is genuine/unmodified
- **Sealed storage** — Data encrypted and tied to specific system state

**TPM Versions:**
- TPM 1.2 — Older, SHA-1 based
- TPM 2.0 — Current standard, supports SHA-256, more algorithms

---

### 4. Secure Boot Process

```
Power On -> UEFI Firmware -> Checks digital signatures -> Loads bootloader
                                     |
                              Signature valid? 
                              YES -> Continue boot
                              NO  -> HALT (refuse to boot)
```

**Chain of Trust:**
1. UEFI firmware is the root (burned into chip)
2. UEFI verifies bootloader signature
3. Bootloader verifies kernel signature
4. Kernel verifies driver signatures
5. Each step trusts the previous one

**Measured Boot (different from Secure Boot):**
- Doesn't BLOCK untrusted code — just RECORDS what ran
- Stores measurements in TPM Platform Configuration Registers (PCRs)
- Remote attestation server can check if measurements match expected values

---

### 5. Supply Chain Security

**The Problem:** Hardware travels through many hands — designers, manufacturers, assemblers, shippers, resellers. Any point could introduce tampering.

| Risk | Description | Mitigation |
|------|-------------|------------|
| **Counterfeit hardware** | Fake/cloned components | Buy from authorized distributors only |
| **Tampering in transit** | Modifications during shipping | Tamper-evident packaging, chain of custody |
| **Malicious firmware** | Backdoored firmware pre-installed | Firmware hash verification, trusted sources |
| **Insider threat at manufacturer** | Employee inserts backdoor | Auditing, trusted foundry programs |
| **Third-party component risk** | Sub-components from untrusted sources | Bill of materials review, component testing |

**Mitigations:**
- Trusted supplier programs
- Hardware integrity verification on receipt
- Firmware hash validation against vendor-published values
- Anti-tamper mechanisms (epoxy, tamper-evident seals)
- Regular hardware audits

---

### 6. Firmware Security

**Firmware = Software embedded in hardware** (BIOS/UEFI, device firmware, controller firmware)

**Why firmware is dangerous:**
- Runs BELOW the operating system (OS can't see it)
- Persists through OS reinstalls and drive wipes
- Often lacks security controls (no antivirus for firmware)
- Rarely updated (many never patched)
- If compromised = total, persistent system control

**Firmware Attacks:**
- UEFI rootkits (survive OS reinstall)
- BMC (Baseboard Management Controller) attacks
- NIC firmware backdoors
- SSD/HDD controller manipulation

**Protections:**
- Secure Boot (verify firmware signatures)
- UEFI firmware updates from trusted sources
- Intel Boot Guard / AMD Platform Secure Boot
- Firmware integrity monitoring

---

### 7. Hardware Security Modules (HSM)

**ELI5:** An HSM is like a bank vault specifically designed to store and use cryptographic keys. The keys never leave the vault — computations happen inside.

**Use Cases:**
- Certificate Authority key storage
- Payment card transaction processing (PCI-DSS requirement)
- Database encryption key management
- Code signing
- TLS/SSL termination

**Key Properties:**
- FIPS 140-2/3 certified (government validation)
- Tamper-resistant (self-destructs if opened)
- Dedicated cryptographic processing
- Audit logging of all key operations

---

### 8. Self-Encrypting Drives (SEDs)

**Definition:** Storage drives with built-in encryption hardware that encrypts all data automatically.

**Advantages:**
- No performance impact (hardware acceleration)
- Transparent to OS
- Instant secure erase (destroy encryption key = all data unrecoverable)
- Compliant with FIPS 140-2

**Standard:** TCG Opal — industry standard for SED management

---

### 9. Hardware Disposal and Sanitization

| Method | What It Does | Use Case |
|--------|-------------|----------|
| **Clear** | Overwrite with zeros/patterns | Reuse within organization |
| **Purge** | Cryptographic erase or degaussing | Reuse by untrusted party |
| **Destroy** | Physical destruction (shredding, incineration) | Highest classification |

**NIST SP 800-88** — Guidelines for Media Sanitization

**Key Rule:** Deleting files or formatting does NOT remove data. Proper sanitization is required.

---

### 10. Anti-Tamper Mechanisms

| Mechanism | Purpose |
|-----------|---------|
| **Tamper-evident seals** | Visual indication if opened/modified |
| **Epoxy coating** | Prevents physical access to circuitry |
| **Mesh sensors** | Detects attempts to probe internal circuits |
| **Zeroization** | Automatically erases keys if tampering detected |
| **Enclosures** | Locked cases preventing physical access |
| **Asset tags** | Track hardware through lifecycle |

---

## SOC L1 Analogy

**Scenario:** Your organization receives new network switches. Before deployment:

1. **Verify source** — Purchased from authorized distributor?
2. **Check packaging** — Tamper-evident seals intact?
3. **Validate firmware** — Hash matches vendor-published value?
4. **Update firmware** — Apply latest security patches before deployment
5. **Configure securely** — Disable unnecessary services, change defaults
6. **Monitor** — Watch for unexpected firmware changes in logs

If post-deployment you see a switch with firmware that doesn't match the known-good hash — that's a potential supply chain compromise. Escalate immediately.

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| Root of Trust components | "TSS-UM" = TPM, Secure Boot, Sealed Storage, UEFI, Measured Boot |
| TPM functions | "SKIPS" = Storage, Key generation, Integrity, Platform attestation, Sealed storage |
| Secure Boot chain | "UFBK-D" = UEFI, Firmware, Bootloader, Kernel, Drivers (each verifies next) |
| HSM purpose | "Keys never leave the vault" |
| Sanitization levels | "CPD" = Clear, Purge, Destroy (increasing severity) |
| Supply chain risk | "Trust but verify — and verify the verifier" |
| Firmware danger | "Below the OS, beyond the antivirus" |

---

## 5 Practice Questions

### Question 1
An organization wants to ensure that encryption keys are stored in a tamper-resistant device certified to government standards and that keys never exist in plaintext outside the device. Which solution is MOST appropriate?

A) TPM 2.0  
B) Hardware Security Module (HSM)  
C) Self-Encrypting Drive  
D) USB hardware token

### Question 2
A laptop uses Secure Boot. A technician attempts to boot from an unsigned USB drive containing a Linux live distribution. What will happen?

A) The system will boot normally from the USB  
B) The system will refuse to boot because the bootloader is unsigned  
C) The system will boot but disable network access  
D) The system will format the USB drive

### Question 3
During a hardware audit, a switch is found with firmware whose hash doesn't match the vendor's published value. What does this MOST likely indicate?

A) Normal firmware auto-update  
B) Potential supply chain compromise or unauthorized modification  
C) Hardware failure requiring replacement  
D) Incompatible firmware version

### Question 4
An organization needs to dispose of hard drives that contained Top Secret classified data. According to NIST SP 800-88 guidelines, which sanitization method is MOST appropriate?

A) Clear (overwrite with zeros)  
B) Purge (cryptographic erase)  
C) Destroy (physical shredding/incineration)  
D) Format (quick format the drive)

### Question 5
Which technology allows a system to prove to a remote server that its boot process has not been tampered with?

A) Full Disk Encryption  
B) TPM Remote Attestation  
C) Host-based Firewall  
D) Antivirus Real-time Scanning

---

## Answer Key

**Q1: B)** HSMs are FIPS-certified, tamper-resistant devices designed specifically for key management where keys never leave the device.

**Q2: B)** Secure Boot verifies digital signatures — unsigned bootloaders are rejected and the system halts.

**Q3: B)** Firmware hash mismatch indicates unauthorized modification — potential supply chain compromise requiring investigation.

**Q4: C)** Top Secret data requires physical destruction — clearing or purging is insufficient for highest classifications.

**Q5: B)** TPM Remote Attestation uses PCR measurements to prove boot integrity to a remote verifier.
