# Section 28: Hardware Assurance Best Practices

## Section Title & Core Concept

**Core Concept:** *Hardware assurance* is the discipline of guaranteeing that the physical chips, firmware, and devices in your environment are **genuine, untampered, and trustworthy from manufacture to decommission**. Software security is meaningless if the hardware underneath it has a backdoored chip or a counterfeit BIOS. CySA+ tests three big areas: **supply chain risk**, **roots of trust** (TPM, HSM, Secure Boot), and **firmware/BIOS protection**. This is why nation-state actors target chip foundries — they're attacking *below* the operating system.

---

## Detailed Breakdown

### 1. Why Hardware Assurance Matters

Imagine buying a "factory-sealed" laptop, but along the way someone slipped a malicious chip onto the motherboard. Your antivirus, EDR, and firewall sit *above* that chip and never see it. The 2018 *Bloomberg "Big Hack"* story (disputed but illustrative) and the 2020 SolarWinds-era concerns made hardware supply chain a board-level worry.

Three big risk categories:
- **Counterfeit / cloned components** (cheap fakes that fail or contain malware).
- **Tampered components** (modified during shipping or at a vendor).
- **Backdoored designs** (the manufacturer themselves planted something).

### 2. Supply Chain Risk Management (SCRM)

NIST SP 800-161 is *the* document. Major moves an enterprise must make:

- **Vendor due diligence** — financial health, ownership, country of origin (foreign ownership/control review), security posture (SOC 2, ISO 27001).
- **Trusted Foundry Program** — DoD-accredited US semiconductor manufacturers (Microelectronics Trust).
- **Original Equipment Manufacturer (OEM) sourcing** — buy directly or from authorized resellers, never gray-market.
- **Tamper-evident packaging** — seals, holograms, factory-fresh tape.
- **Chain of custody** documentation from factory to receiving dock.
- **Contractual obligations** — right-to-audit, breach notification, secure-disposal terms.
- **Hardware Bill of Materials (HBOM)** — component-level inventory, analogous to SBOM for software.
- **Component validation on receipt** — visual inspection, X-ray, JTAG checks for sensitive items.

### 3. Roots of Trust (RoT) — Anchoring Trust in Silicon

A *root of trust* is a hardware element you start trusting and build the rest of the chain on top of. If the RoT is compromised, every layer above is compromised.

#### A. Trusted Platform Module (TPM)
A small dedicated chip on the motherboard (or firmware-emulated as **fTPM**). Standardized by the **Trusted Computing Group (TCG)**.

Capabilities:
- **Endorsement Key (EK)** — burned-in unique key, identifies the TPM.
- **Storage Root Key (SRK)** — generates child keys for sealed storage.
- **Platform Configuration Registers (PCRs)** — measurement registers updated by every component during boot. Used for **attestation**.
- **Sealing / Binding** — encrypts data such that it can only be decrypted on this exact platform with the right boot state.
- **Random number generation**.

Used by: BitLocker, Windows Hello, measured boot, remote attestation in enterprise endpoints.

#### B. Hardware Security Module (HSM)
A dedicated hardware appliance (FIPS 140-2/140-3 validated) for high-value cryptographic operations: CA private keys, payment processing (PIN encryption), code signing.

| TPM | HSM |
|---|---|
| Per-device, low cost | Datacenter appliance, expensive |
| Bound to one host | Networked, multi-tenant |
| Boot integrity, disk encryption | CA roots, code signing, PCI key storage |

Cloud variants: **AWS CloudHSM**, **Azure Key Vault HSM**, **Google Cloud HSM**.

#### C. Trusted Execution Environment (TEE)
An isolated execution environment *inside* a regular CPU.
- **Intel SGX** — Software Guard Extensions: encrypted "enclaves."
- **AMD SEV** — Secure Encrypted Virtualization: per-VM memory encryption.
- **ARM TrustZone** — secure-world / normal-world split (mobile).
- **Apple Secure Enclave** — separate sub-processor in Apple silicon.

#### D. Hardware Root of Trust extends "up the stack" via:
- **DRTM (Dynamic Root of Trust for Measurement)** — Intel TXT, AMD SKINIT — re-roots trust *after* boot.
- **SRTM (Static Root of Trust for Measurement)** — measurements taken from power-on.
- **Measured Boot** — every stage's hash is recorded into TPM PCRs.
- **Secure Boot (UEFI)** — only signed bootloaders allowed; rejects unsigned.

### 4. UEFI vs. Legacy BIOS

**UEFI** is the modern firmware spec replacing 1980s BIOS. Key advantages:

- **Secure Boot** — chains of trust verify each binary signature before load.
- **GPT partitioning** support (huge disks).
- **Secure firmware update** — signed by vendor.
- **Extensible / scriptable**.

Threats targeting firmware:
- **Bootkits / rootkits** below the OS (LoJax, MoonBounce, BlackLotus).
- **Firmware implants** in BMC/iLO/iDRAC management controllers.
- **UEFI variable corruption** to bypass Secure Boot.
- **Supply chain firmware tampering**.

Defenses:
- **Secure Boot enabled, Microsoft 3rd-party CA disabled when possible.**
- **Firmware updates only from vendor signed images** (BIOSConnect / Dell Command Update / Lenovo Vantage / HP Sure Start).
- **TPM-backed measured boot + remote attestation**.
- **Firmware integrity scanners** (CHIPSEC, fwupd, Eclypsium, Binarly).
- **NIST SP 800-147 / 800-193** — BIOS protection / platform firmware resiliency.

### 5. Anti-Tamper / Physical Security on Hardware

- **Tamper-evident seals** on chassis.
- **Tamper-resistant screws / mesh layers** that destroy keys when breached.
- **Zeroization** — automatic secret erasure on tamper detection (FIPS Level 3+).
- **Epoxy potting** of sensitive components.
- **Passive techniques** — anti-probing, anti-fault-injection (glitch protection).
- **Active monitoring** — chassis intrusion sensors, environmental sensors.

### 6. Self-Encrypting Drives (SED) and FIPS Validation

- **SED** = drive performs full-disk encryption in the controller; no host CPU overhead.
- Standards: **TCG Opal 2.0**, **TCG Enterprise**, **FIPS 140-2/140-3**.
- **Instant Secure Erase (ISE)** — destroy the drive's media encryption key, rendering all data unreadable in seconds.
- **Pre-Boot Authentication (PBA)** — unlock SED before OS loads.

### 7. Hardware-Level Vulnerabilities (must-know)

| Vulnerability | What it does | Exam-level summary |
|---|---|---|
| **Spectre / Meltdown (2018)** | Speculative-execution side channels | Leak privileged memory; mitigated by microcode + OS patches |
| **Rowhammer** | DRAM bit-flips by repeated row access | Privilege escalation in shared memory |
| **L1TF / Foreshadow** | Speculative L1 cache leak | Affects Intel SGX |
| **MDS / RIDL / Fallout / ZombieLoad** | Microarchitectural data sampling | Cross-thread data leak; HT disable in some cases |
| **PortSmash** | Side-channel via CPU port contention | Crypto key extraction |
| **CacheOut / SRBDS** | New cache-side leaks | Microcode mitigations |
| **Hertzbleed (2022)** | Frequency scaling timing side-channel | Crypto leakage |

These cannot be patched at OS-only — require **microcode** updates from CPU vendor pushed via firmware/UEFI/Linux microcode package.

### 8. Firmware Update / Lifecycle Best Practices

- **Inventory firmware versions** alongside software (HBOM/SBOM crossover).
- **Signed updates only**; verify hash/signature before flashing.
- **Test in staging**; firmware bricks happen.
- **Roll-out plan with rollback** (some platforms support A/B firmware slots — *secure dual-bank update*).
- **Track CVEs**: NIST NVD now tags firmware CVEs.
- **Decommissioning**: zeroize, factory reset, then physically destroy if classified.

### 9. End-of-Life (EOL) and Disposal

NIST SP 800-88 — *Media Sanitization*:
- **Clear** — overwrite logically (basic).
- **Purge** — cryptographic erase, secure erase, degauss (for magnetic).
- **Destroy** — shred, incinerate, pulverize.

Choice depends on **data classification + reuse plan** (reuse internally → Clear; release to public → Purge or Destroy).

Document the disposal — **certificate of destruction** for audit.

### 10. Bus / Component-Level Concepts (less common but appears)

- **JTAG** — debug port; can dump firmware if left enabled in production.
- **SPI / I²C buses** — flash chips that hold firmware; readable with $20 clip + tool.
- **PCIe DMA attacks** — Thunderbolt / FireWire devices reading host memory (DMA). Mitigation: VT-d / IOMMU enforcement, kernel DMA protection, disable Thunderbolt boot devices.
- **USB-based attacks** — Rubber Ducky, BadUSB, O.MG cable.

### 11. Trusted Foundry & Anti-Counterfeit

- **Trusted Foundry (DMEA accreditation)** — chips manufactured in cleared US fabs.
- **Counterfeit detection**: external visual, X-ray, decapsulation, electrical test, blockchain-based provenance trials.
- **DNA marking / nano-tagging** of components for authenticity.

### 12. eFuse / Anti-Rollback

- **eFuses** — one-time-programmable bits used to lock production firmware so older (vulnerable) versions cannot be re-flashed (rollback protection).
- Critical for IoT, consoles, mobile, and military-grade devices.

---

## SOC L1 Analogy

A new batch of laptops arrives at your office. Before any user touches them you, the SOC, perform receiving validation:

1. **Tamper-evident seals intact?** Photograph and document. Anything unsealed → quarantine.
2. **Vendor-signed firmware/BIOS** confirmed via Eclypsium agent — reports baseline measurement to your SIEM.
3. **TPM 2.0 present** and enabled. Remote-attest the PCR values against the known-good template before joining domain.
4. **Secure Boot ON** and **Microsoft 3rd-party UEFI CA OFF** (block signed-but-unwanted bootloaders like some Linux livecd kits).
5. **BitLocker** turned on, **TPM-only or TPM+PIN** — sealed against the boot state. If anyone alters boot order or BIOS, BitLocker recovery key required.
6. **Asset enrolled** in Intune/MDM with a hardware-attestation policy. **Splunk** ingests TPM attestation events; any drift triggers an alert.

If a year later that laptop's PCR-7 (Secure Boot policy) suddenly changes after a firmware update, your dashboard lights up — you investigate whether the update was authorized or a sign of tampering.

---

## Mnemonics / Cheat Sheet

- **Hardware RoT trio:** **"TPM-HSM-TEE"** → Trusted **P**latform Module, **H**ardware **S**ecurity Module, **T**rusted **E**xecution Environment.
- **TPM vs HSM:** **"T**PM = **T**iny on a board" / "**H**SM = **H**efty in a rack."
- **Boot security trio:** **"Secure-Measured-Trusted"** → Secure Boot (signature check), Measured Boot (PCR record), Trusted Boot (RoT chain).
- **SCRM mantra:** **"Trust, then Verify"** — vendor due diligence + tamper-evident receiving.
- **NIST 800-88 disposal stages:** **C-P-D** → **C**lear, **P**urge, **D**estroy.
- **Speculative-execution attack family:** **"S-M-Z-F-L"** → **S**pectre, **M**eltdown, **Z**ombieLoad, **F**oreshadow, **L**1TF.
- **TPM components:** **"EK / SRK / PCR"** → Endorsement Key, Storage Root Key, Platform Config Registers.
- **TEE vendors:** **Intel SGX / AMD SEV / ARM TrustZone / Apple Secure Enclave**.
- **Anti-rollback** → think "**eFuse = no going back**."
- **Trusted Foundry** = "**US-fab-only chips**."

---

## 5 Practice Questions

**Q1.** A hospital is purchasing 500 new clinical workstations. Which combination MOST effectively mitigates supply chain risk for the hardware?
A. Buy from the cheapest gray-market reseller and run AV on receipt
B. Purchase directly from the OEM, require tamper-evident packaging, and verify firmware signatures during imaging
C. Reformat the drives with a factory ISO before deployment
D. Use the laptops only on isolated VLANs without any onboarding checks

**Q2.** Which on-board component is BEST described as a hardware chip used to seal cryptographic keys to a specific platform's boot state, enabling features like BitLocker and remote attestation?
A. HSM
B. TPM
C. Smart card
D. UEFI variable

**Q3.** During a firmware audit, an analyst discovers that a server allows the BIOS to be downgraded to a 2-year-old version that is publicly known to bypass Secure Boot. Which mitigation BEST addresses this finding?
A. Disable Secure Boot entirely
B. Move the server to a guest VLAN
C. Enable firmware anti-rollback (e.g., eFuse-based or signed-version-floor enforcement)
D. Remove the TPM from the motherboard

**Q4.** Which CPU-level mitigation is REQUIRED to address Spectre and Meltdown beyond OS-level patches?
A. Increase RAM
B. Apply CPU microcode updates (often delivered via UEFI/firmware or OS microcode package)
C. Disable virtualization features in the BIOS
D. Replace the SSD with an HDD

**Q5.** An organization plans to release used hard drives to a charity. The drives held internal company data classified as "Internal Use Only." Per NIST SP 800-88, which sanitization method is MOST appropriate before releasing the drives?
A. Single overwrite with zeros (Clear)
B. Cryptographic erase or degauss (Purge)
C. Physical destruction (shred)
D. Quick format only

---

### Answer Key & Detailed Explanations

**Q1 — B. Purchase directly from the OEM, require tamper-evident packaging, and verify firmware signatures during imaging.**
Direct-from-OEM (or authorized reseller) reduces gray-market counterfeit risk; tamper-evident packaging supports chain-of-custody integrity; firmware signature verification confirms the hardware wasn't intercepted in transit. (A) maximizes risk. (C) doesn't help because firmware-level threats sit beneath the OS. (D) ignores the actual risk, just hides it.

**Q2 — B. TPM.**
The TPM stores keys, holds Platform Configuration Registers, performs sealing/binding, and integrates with BitLocker, Windows Hello, and remote attestation. HSM (A) is a separate appliance for high-volume crypto. Smart cards (C) are user-side credential containers. UEFI variables (D) are firmware data, not crypto chips.

**Q3 — C. Enable firmware anti-rollback (e.g., eFuse-based or signed-version-floor enforcement).**
Anti-rollback enforces a minimum acceptable firmware version so attackers can't downgrade to a vulnerable build. Disabling Secure Boot (A) makes things worse. VLAN moves (B) don't fix firmware. Removing the TPM (D) destroys integrity capabilities entirely.

**Q4 — B. Apply CPU microcode updates (often delivered via UEFI/firmware or OS microcode package).**
Spectre and Meltdown exploit speculative-execution behaviors that live inside the silicon. OS patches mitigate some attack vectors but full mitigation requires CPU microcode updates from Intel/AMD, distributed via BIOS or OS package. (A), (C), (D) are unrelated.

**Q5 — B. Cryptographic erase or degauss (Purge).**
NIST 800-88 maps "Internal Use Only" data being released *outside* the organization to **Purge**. Clear (A) is appropriate only when media stays in the same security domain. Destroy (C) is reasonable for highly sensitive data but renders the drive unusable for the charity. Quick format (D) is not a sanctioned method.

---

> **Section 28 takeaway for the exam:** Memorize **TPM ≠ HSM**, the **boot trio** (Secure / Measured / Trusted), and **NIST 800-88 stages** (Clear / Purge / Destroy). Understand that hardware-level attacks (Spectre family, firmware bootkits) sit *below* the OS and need *firmware-level* defenses (microcode, signed firmware, anti-rollback). When in doubt, the right answer involves **OEM sourcing, tamper-evident packaging, signed firmware, and TPM-based attestation**.
