# Section 29: Specialized Technology

## Section Title & Core Concept

**Core Concept:** Beyond the laptops, servers, and routers a SOC normally watches lies a *jungle* of specialized devices: factory PLCs, hospital infusion pumps, smart thermostats, point-of-sale terminals, drones, vehicles, smart meters, even SCADA systems controlling power grids. These devices are **resource-constrained, often unpatched for years, frequently use legacy protocols, and may have safety-of-life implications**. CySA+ tests your ability to recognize each category, list its unique risks, and apply the appropriate (often *compensating*) controls.

---

## Detailed Breakdown

### 1. Operational Technology (OT) — ICS, SCADA, DCS

**Operational Technology (OT)** is the broad term for systems that *interact with the physical world* — turning valves, opening breakers, running conveyor belts.

- **ICS (Industrial Control System)** — umbrella term.
- **SCADA (Supervisory Control and Data Acquisition)** — geographically distributed (oil pipelines, power grids, water).
- **DCS (Distributed Control System)** — local plant-wide (chemical, refining).
- **PLC (Programmable Logic Controller)** — the workhorse field device that reads sensors and drives actuators.
- **RTU (Remote Terminal Unit)** — like a PLC but designed for remote SCADA links.
- **HMI (Human-Machine Interface)** — operator workstation showing the process graphically.
- **Historian** — time-series database of process variables (OSIsoft PI is the famous one).
- **Engineering Workstation (EWS)** — programs PLCs.

#### Purdue Enterprise Reference Model (the *exam favorite*)
Five levels separating IT and OT:

| Level | Layer | What lives there |
|---|---|---|
| **5** | Enterprise / IT | ERP, email, internet |
| **4** | Site Business / IT | Plant scheduling, MES |
| **3** | Site Operations | Historians, engineering workstation, AV server |
| **2** | Supervisory / HMI | SCADA HMI, control room |
| **1** | Basic Control | PLCs, RTUs, controllers |
| **0** | Process / Field | Sensors, actuators, motors |

Between Level 3 and Level 4 sits the **Industrial DMZ (iDMZ)** — the chokepoint for IT-to-OT traffic.

#### Common ICS Protocols
| Protocol | Notes |
|---|---|
| **Modbus / Modbus TCP** | Cleartext, no auth, port 502 |
| **DNP3** | Used in electric utilities |
| **Profinet / Profibus** | Industrial Ethernet (Siemens) |
| **EtherNet/IP** | CIP protocol (Rockwell/Allen-Bradley) |
| **OPC / OPC UA** | Universal data exchange; UA adds security |
| **IEC 60870-5-104 / IEC 61850** | Power utility protocols |
| **HART** | Layered over 4-20 mA loops |

#### ICS Threats (notable)
- **Stuxnet** (2010) — destroyed Iranian centrifuges via PLC tampering.
- **Industroyer / CrashOverride** (Ukraine 2016) — power grid blackout malware.
- **Triton/Trisis** (2017) — targeted Schneider Triconex safety systems.
- **CHERNOVITE / PIPEDREAM** (2022) — modular ICS attack toolkit.
- **Colonial Pipeline ransomware** (2021) — IT compromise that shut OT for safety.

#### ICS Defense Frameworks
- **NIST SP 800-82** — Guide to ICS Security.
- **IEC 62443** — Industrial Automation and Control Systems Security.
- **NERC CIP** — North American Electric Reliability Corporation Critical Infrastructure Protection (mandatory for electric utilities).

#### Why "Just Patch It" Fails in OT
- **24/7 uptime** — patching may require shutdown.
- **Vendor warranty** — change voids support.
- **Safety re-certification** — months long.
- **Legacy OS** — Windows XP, embedded firmware no longer maintained.
- **Network unreliability** — can't push updates to remote field devices.
- **Real-time constraints** — even a 50-ms scan delay can fail safety logic.

Defenses lean toward **passive monitoring** (Claroty, Dragos, Nozomi, Tenable.OT), **strict segmentation**, **unidirectional gateways (data diodes)**, and **safety-system isolation**.

### 2. Internet of Things (IoT)

Definition: any internet-connected device that *isn't* a traditional computer.
Examples: smart cameras, doorbells, light bulbs, thermostats, smart TVs, refrigerators, smart speakers, fitness trackers, smart-city sensors.

**Common IoT problems:**
- Default / hardcoded credentials.
- No or rare firmware updates.
- Cleartext protocols (Telnet, HTTP, MQTT without TLS).
- Excessive permissions / always-on listening.
- Cheap chipsets with no Secure Boot.
- Side-channel data leaks (location, voice).
- Lack of asset visibility — they appear and disappear from the network.

**Famous IoT incident:** **Mirai botnet** (2016) — compromised tens of thousands of IoT devices via default credentials, launched 1+ Tbps DDoS against Dyn.

**Defenses:**
- Dedicated IoT VLAN with egress filtering.
- Disable UPnP and other auto-discovery.
- Inventory via fingerprinting (Nessus IoT plugins, Armis, Forescout).
- Enforce vendor-update lifecycle in procurement.

**Standards:**
- **NIST SP 800-213 / NISTIR 8259** — IoT cybersecurity baseline.
- **ETSI EN 303 645** — European consumer IoT standard.

### 3. Industrial IoT (IIoT)

Where OT meets IoT — sensors and edge devices in factories that stream data to cloud analytics. All the above OT *and* IoT issues combined. Use **edge gateways with brokered traffic, certificate-based auth, and OPC UA** instead of raw Modbus.

### 4. Embedded Systems & Firmware

Tiny computers built for one task: routers, smart meters, printers, IP cameras, network switches, PLCs.

- **RTOS (Real-Time Operating System)** — VxWorks, QNX, FreeRTOS, Zephyr — deterministic timing.
- **Bare-metal microcontrollers** — no OS, code runs directly.
- **SoC (System on Chip)** — CPU + memory + peripherals on one chip.
- **FPGA (Field-Programmable Gate Array)** — reprogrammable hardware logic.
- **ASIC** — fixed-function chip.

Vulnerabilities tend to live in:
- Outdated networking stacks (Ripple20, URGENT/11 — bugs in Treck and VxWorks TCP/IP).
- Hardcoded creds.
- Open debug interfaces (JTAG, UART) shipped to production.
- Unauthenticated firmware update channels.

### 5. Mobile Devices

#### Threat model
- **Lost / stolen** devices.
- **Jailbroken / rooted** devices (loss of integrity).
- **Sideloading** of unverified apps (Android side-load, iOS profiles).
- **Spyware** (Pegasus, NSO Group tooling).
- **Public Wi-Fi MITM**.
- **Bluetooth / NFC attacks** (BlueBorne, BLE relay).
- **Phishing via SMS (smishing)** / app-based phishing.
- **Insecure data-at-rest** (un-encrypted local storage).

#### Controls
- **MDM (Mobile Device Management)** — Intune, Jamf, MaaS360, Workspace ONE.
- **MAM (Mobile Application Management)** — manage just the corporate apps on personal devices.
- **MDM features**: device encryption enforcement, screen lock, remote wipe, app allow/blocklist, jailbreak detection, geofencing, certificate-based Wi-Fi/VPN, conditional access.
- **Containerization / dual persona** — separate work and personal data.
- **Conditional Access** — block sign-in unless device is compliant.
- **EMM (Enterprise Mobility Management)** = MDM + MAM + identity.

#### BYOD Approaches
- **BYOD** — user-owned, company-managed via MAM.
- **CYOD** — Choose Your Own Device from approved list, company-owned.
- **COPE** — Corporate-Owned, Personally Enabled.
- **COBO** — Corporate-Owned, Business Only (most restrictive).

### 6. Point-of-Sale (POS) Systems

Combine card readers, embedded computers, networking, and store-floor accessibility — a high-value, often-attacked target.

#### POS Risks
- **RAM scraping** — Target/Home Depot breaches; malware reads card data from process memory before encryption.
- **Skimmer overlays** on swipe readers.
- **Default vendor credentials** on the POS Windows host.
- **Flat networking** between POS and back-office.

#### Defenses
- **EMV chip cards** (replaced magstripe-only).
- **End-to-End / Point-to-Point Encryption (P2PE)** — card data encrypted at the reader head before reaching the POS host.
- **Tokenization** — replace PAN with a non-reversible token.
- **Network segmentation** — POS on isolated VLAN, no internet.
- **PCI DSS scope reduction** via P2PE certification.

### 7. Vehicles, Drones, and Avionics

- **Vehicles** — modern cars have 70–100 ECUs on the **CAN bus** (cleartext, no authentication). Telematics, infotainment, OTA updates open new attack surfaces. Famous **Jeep Cherokee hack (2015)**.
- **OBD-II port** can be a wired entry point.
- **Aviation** — ARINC 429 / 664 buses, ACARS communications, ADS-B unauthenticated transmissions.
- **Drones / UAS** — RF link, GPS spoofing, Wi-Fi / 4G command channels, Remote ID broadcasting (FAA mandated).
- **Maritime** — AIS spoofing, ECDIS attacks.

### 8. Medical Devices

- **FDA-regulated** — patches require re-certification.
- **PHI / patient safety** stakes.
- **Networked imaging** (PACS / DICOM) and **HL7** message buses.
- **Insulin pumps, pacemakers, infusion pumps** — wireless attack research.
- **Defenses**: dedicated Biomed VLAN, NAC profiling, vendor-patch SLAs, device monitoring (Medigate/Claroty Medical, Cynerio, Asimily).
- **Standards:** HIPAA Security Rule + FDA Pre/Post-market guidance, IEC 80001 risk management for medical IT.

### 9. Specialized OS / Containers / Virtualization

- **Hypervisor** types: **Type 1** (bare-metal, ESXi/Hyper-V/KVM) vs **Type 2** (hosted, VMware Workstation/VirtualBox).
- **VM escape** — vulnerability that breaks isolation, the catastrophic risk.
- **Container** — share the host kernel; lighter, faster than VMs. Risks: image vulns, broken namespace isolation, mounted Docker socket.
- **Container security tools**: Trivy, Anchore, Falco, Sysdig, Prisma.
- **Serverless / FaaS** — covered in Section 38.

### 10. Defenses Common Across Specialized Tech

- **Inventory + Classification** (you can't protect what you don't see).
- **Network Segmentation / iDMZ / VLANs / firewalls**.
- **Passive monitoring** when active scanning is unsafe.
- **Strict allowlisting** of inbound and outbound flows.
- **Vendor management** — security clauses in contracts, patch SLAs.
- **Compensating controls** — air-gap, jump-host access, manual approvals, restricted USBs.
- **Detection content** focused on protocol anomalies (e.g., new Modbus write to a critical register from an unexpected source).
- **Incident response playbooks** specific to safety-critical devices (when DO you "rip the network cable" vs not).

---

## SOC L1 Analogy

A water utility's **Splunk** dashboard receives passive ICS monitoring telemetry from a Dragos sensor. At 02:14 AM you see:

> *"Modbus function code 06 (Write Single Register) sent from engineering workstation 10.50.3.7 to PLC-PUMP-04 — register 40012, value 0x0064. Outside normal operating window. Originating user: not in ICS-engineer group."*

Translation: someone is trying to *change* a pump set-point at 2 AM from an account that shouldn't be able to.

1. Confirm via **Wireshark / sensor PCAP** that the Modbus write actually happened.
2. Pivot to identity logs — was the EWS logged into by an authorized engineer? Was MFA bypassed?
3. Map to MITRE ATT&CK for ICS: **T0855 (Unauthorized Command Message)**.
4. Engage the on-call ICS engineer to confirm safe state on PLC-PUMP-04. Coordinate with operations — *do not* unplug a live pump network without a safety review.
5. Containment likely includes **disabling the EWS account, revoking PLC-PUMP-04 write permission, and logging an iDMZ rule violation**.
6. Compliance angle: NERC CIP-008 mandates incident reporting timelines if it's a BES Cyber Asset.

That entire workflow only works because the network is properly segmented (Purdue Level 3 ↔ 2 traffic visible to passive sensor) and the SOC understands ICS protocols.

---

## Mnemonics / Cheat Sheet

- **Purdue Model levels (top → bottom):** **"Enterprise – Site IT – Site Ops – Supervisory – Control – Process"** → "5/4/3/2/1/0."
- **ICS protocols:** **"M-D-O-P-I"** → **M**odbus, **D**NP3, **O**PC UA, **P**rofinet, **I**EC 61850.
- **OT trio:** "**SCADA = wide; DCS = local; ICS = umbrella**."
- **OT vs IT priorities:** "**SAR vs CIA**" — Safety / Availability / Reliability for OT vs Confidentiality / Integrity / Availability for IT (note **availability is shared**).
- **Mobile ownership models:** **"BYOD / CYOD / COPE / COBO"** → "**Bring / Choose / Owned-Personal / Owned-Business**."
- **POS triple defense:** **"EMV + P2PE + Tokenization"** → "Embedded chip, Encrypted in transit, Tokenized at rest."
- **IoT Mirai mantra:** "**Default creds = Mirai feed**."
- **NIST guide for ICS:** **800-82**.
- **ICS standards trio:** **800-82 / IEC 62443 / NERC CIP**.
- **VM escape** = catastrophic isolation break — keep hypervisor patched and minimal.

---

## 5 Practice Questions

**Q1.** A water-treatment utility has discovered that PLCs at Purdue Level 1 are exchanging unauthenticated Modbus traffic with the corporate IT network at Level 4. Which architectural improvement BEST addresses the issue?
A. Implement an Industrial DMZ between Levels 3 and 4 to broker IT/OT traffic
B. Move all PLCs onto the corporate VLAN for easier management
C. Disable Modbus on the PLCs entirely
D. Install antivirus on the PLCs

**Q2.** A SOC analyst is asked to identify the BEST monitoring approach for a fleet of legacy PLCs that cannot tolerate active scanning. Which option meets the requirement?
A. Tenable Nessus credentialed scan during business hours
B. Nmap aggressive scan after midnight
C. Passive network monitoring sensor on a SPAN port (e.g., Dragos, Claroty, Nozomi)
D. Disable monitoring entirely to avoid downtime risk

**Q3.** Which combination of controls is MOST associated with reducing PCI DSS scope for a retail merchant's point-of-sale environment?
A. Storing PAN in plaintext for fraud analytics
B. End-to-end encryption (P2PE), tokenization, and POS network segmentation
C. Allowing internet browsing on POS terminals for support
D. Using shared local admin passwords across all POS hosts

**Q4.** Which mobile-deployment model gives the organization the MOST control over a device while still allowing limited personal use?
A. BYOD
B. CYOD
C. COPE
D. COBO

**Q5.** An IoT device shipped with default credentials of `admin/admin` and an open Telnet port was successfully recruited by the Mirai botnet. Which control would have BEST prevented compromise?
A. Allow inbound Telnet only from the LAN
B. Replace default credentials with unique strong passwords and disable Telnet (use SSH or no remote shell)
C. Block outbound HTTPS on the device
D. Enable UPnP for easier remote access

---

### Answer Key & Detailed Explanations

**Q1 — A. Implement an Industrial DMZ between Levels 3 and 4 to broker IT/OT traffic.**
The Purdue model places the **iDMZ between Levels 3 and 4** specifically to mediate IT-OT traffic — historians, jump hosts, anti-malware mirrors — so corporate users never speak directly to control devices. Moving PLCs to the corporate VLAN (B) is the opposite. Disabling Modbus (C) breaks the process. Antivirus on PLCs (D) is generally infeasible.

**Q2 — C. Passive network monitoring sensor on a SPAN port.**
Dragos / Claroty / Nozomi / Tenable.OT monitor traffic *passively*, building an asset inventory and detecting anomalies without injecting probes that could destabilize PLCs. Active credentialed (A) and aggressive Nmap (D) risk crashing the devices. Disabling monitoring (B) violates due diligence.

**Q3 — B. End-to-end encryption (P2PE), tokenization, and POS network segmentation.**
PCI DSS rewards architectures that *remove cardholder data from scope*. P2PE encrypts at the reader head; tokenization replaces PAN with non-reversible tokens; segmentation isolates the POS VLAN. (A), (C), and (D) all *expand* PCI scope and risk.

**Q4 — D. COBO.**
Corporate-Owned, Business-Only is the most locked-down model — no personal usage at all, full MDM control. COPE (C) allows limited personal use. CYOD (B) is choose-from-list, still corporate. BYOD (A) is the least controlled because the device is personally owned.

**Q5 — B. Replace default credentials with unique strong passwords and disable Telnet (use SSH or no remote shell).**
Mirai's primary infection vector was scanning for IoT devices with default Telnet credentials. Removing both the default creds and the cleartext protocol denies the attack. (A) still leaves default credentials usable inside the LAN. (C) doesn't address the inbound Telnet vector. (D) makes the device *more* exposed.

---

> **Section 29 takeaway for the exam:** Recognize the technology category (ICS/IoT/POS/Mobile/Medical/Vehicle), then apply the right *compensating* controls — segmentation, passive monitoring, P2PE/tokenization, MDM, iDMZ. Memorize the **Purdue Model 0-5**, the **OT vs IT priorities (Safety/Availability vs Confidentiality)**, and the **POS-defense trio (EMV + P2PE + Tokenization)**. Patching is rarely the only answer in this domain.
