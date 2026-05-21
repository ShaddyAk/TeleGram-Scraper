# Section 29: Specialized Technology

---

## Core Concept

Specialized technologies are systems that don't fit the traditional IT model — they have unique security requirements, constraints, and risks. This includes IoT, SCADA/ICS, embedded systems, RTOS, and other operational technologies that security analysts must understand to protect modern environments.

---

## Detailed Breakdown

### 1. Internet of Things (IoT)

**What is IoT?** Any "smart" device connected to a network — thermostats, cameras, medical devices, smart locks, industrial sensors, refrigerators, cars.

**Security Challenges:**

| Challenge | Why It's a Problem |
|-----------|-------------------|
| **Limited compute resources** | Can't run antivirus or complex encryption |
| **Rarely patched** | Vendors don't issue updates; users don't apply them |
| **Default credentials** | admin/admin forever — no enforcement to change |
| **Insecure protocols** | Telnet, unencrypted HTTP, weak/no auth |
| **Long lifecycles** | Devices deployed for 10-20 years without updates |
| **Physical access** | Deployed in public/accessible locations |
| **No centralized management** | Shadow IoT — IT doesn't know they exist |

**Mitigations:**
- Dedicated IoT VLAN (network segmentation)
- Monitor for anomalous traffic
- Change all default credentials
- Disable unnecessary services (Telnet, UPnP)
- Regular firmware updates when available
- Network-level access controls (ACLs)

---

### 2. SCADA / ICS (Industrial Control Systems)

**Definitions:**
- **SCADA** = Supervisory Control and Data Acquisition (monitors and controls remote equipment)
- **ICS** = Industrial Control Systems (broader term for all industrial automation)
- **PLC** = Programmable Logic Controller (hardware that directly controls equipment)
- **DCS** = Distributed Control System (controls processes within a single plant)
- **HMI** = Human Machine Interface (operator's screen/dashboard)
- **RTU** = Remote Terminal Unit (collects data from remote sensors)

**Where SCADA/ICS is used:**
- Power grid / electrical utilities
- Water treatment plants
- Manufacturing / assembly lines
- Oil & gas pipelines
- Transportation systems
- Nuclear facilities

**Security Challenges:**

| Challenge | Description |
|-----------|-------------|
| **Availability > Confidentiality** | Downtime = safety risk/lives lost |
| **Legacy systems** | Windows XP, unpatched for decades |
| **Proprietary protocols** | Modbus, DNP3, BACnet (designed without security) |
| **No encryption** | Most OT protocols transmit in cleartext |
| **Cannot patch easily** | System reboot = production shutdown |
| **Safety concerns** | Active scanning could crash controllers |
| **Long lifecycles** | 15-30 year operational lifetime |

**OT-Specific Protocols:**

| Protocol | Use Case | Port | Security |
|----------|----------|------|----------|
| **Modbus** | PLC communication | TCP 502 | None (no auth, no encryption) |
| **DNP3** | Utility SCADA | TCP 20000 | Optional (DNP3 Secure Auth) |
| **BACnet** | Building automation | UDP 47808 | Limited |
| **EtherNet/IP** | Industrial Ethernet | TCP 44818 | Limited |
| **OPC UA** | Industrial data exchange | TCP 4840 | Built-in security |

**Purdue Model (ICS Network Architecture):**

```
Level 5: Enterprise Network (IT)
Level 4: Business Planning (IT/OT boundary)
Level 3.5: DMZ (Historians, patch management)
Level 3: Site Operations (OT)
Level 2: Area Supervisory Control (HMI, SCADA)
Level 1: Basic Control (PLCs, RTUs)
Level 0: Physical Process (sensors, actuators)
```

**Key Rule:** IT traffic should NEVER directly reach Levels 0-2. The DMZ (Level 3.5) separates IT from OT.

---

### 3. Embedded Systems

**What are they?** Computers built into larger devices with specific functions — routers, printers, medical devices, automotive systems, ATMs, traffic lights.

**Characteristics:**
- Purpose-built for one function
- Limited/no user interface
- Run real-time operating systems (RTOS) or stripped-down Linux
- Difficult or impossible to patch
- Often lack security features

**Security Concerns:**
- Hardcoded credentials
- No encryption
- Debugging interfaces left enabled (JTAG, UART)
- Unvalidated firmware updates
- Buffer overflow vulnerabilities (C/C++ code without protections)

---

### 4. Real-Time Operating Systems (RTOS)

**What is RTOS?** An operating system designed to process data within strict time deadlines. Used where timing is critical.

**Examples:** VxWorks, QNX, FreeRTOS, RTLinux

**Where used:** Medical devices, automotive systems, avionics, industrial control, military systems

**Security Challenges:**
- Minimal security features (no ASLR, no DEP)
- Designed for performance, not security
- Rarely updated
- Limited logging capabilities
- No antivirus support

---

### 5. Mobile Devices

**Security Concerns:**

| Concern | Description |
|---------|-------------|
| **BYOD** | Personal devices with corporate data |
| **Jailbreaking/Rooting** | Bypasses built-in security |
| **App permissions** | Over-privileged applications |
| **Lost/stolen devices** | Data exposure |
| **Insecure WiFi** | Public hotspot attacks |
| **SMS phishing (smishing)** | Social engineering via text |

**MDM (Mobile Device Management) Controls:**
- Remote wipe capability
- App whitelisting/blacklisting
- Enforce encryption and PIN/biometric
- Containerization (separate personal/work data)
- Certificate-based authentication
- GPS tracking (for corporate devices)

---

### 6. Vehicles and Autonomous Systems

**Attack Surfaces:**
- CAN bus (Controller Area Network) — internal vehicle network with no authentication
- OBD-II port — diagnostic interface (physical access)
- Telematics/cellular connections
- Bluetooth, WiFi hotspots
- GPS spoofing
- OTA (Over-the-Air) updates — if compromised, mass exploitation

---

### 7. Drones / UAVs

**Security Concerns:**
- GPS spoofing (redirect/crash)
- Control signal jamming/hijacking
- Data exfiltration (surveillance capabilities)
- Physical safety risk
- Privacy violations

---

### 8. Medical Devices / Healthcare IoT

**Unique Challenges:**
- FDA regulatory requirements
- Patient safety is #1 priority (availability critical)
- Legacy devices (some run Windows 7 or older)
- Biomedical devices on hospital networks
- Cannot easily patch (recertification required)

**Mitigations:**
- Network isolation for medical devices
- Passive monitoring only
- Vendor relationship for patches
- Compensating controls (firewalls, IPS)

---

### 9. Security Best Practices for Specialized Technology

| Practice | Description |
|----------|-------------|
| **Network Segmentation** | Isolate specialized devices from IT network |
| **Passive Monitoring** | Monitor traffic without active scanning |
| **Vendor Management** | Maintain relationships for patches/advisories |
| **Change Control** | Strict change management for any modifications |
| **Physical Security** | Lock down access to devices |
| **Inventory Management** | Know every device on your network |
| **Baseline Monitoring** | Know what "normal" looks like, detect deviations |
| **Compensating Controls** | When patching isn't possible, layer other defenses |

---

## SOC L1 Analogy

**Scenario:** Alert fires — unusual Modbus traffic detected between the corporate network and the SCADA zone.

1. Modbus on port 502 should NEVER cross from IT to OT
2. Check if this is a misconfiguration or potential attack
3. Modbus has NO authentication — anyone who reaches it has full control
4. If an attacker is on the IT network and can reach Modbus, they can manipulate industrial processes
5. Escalate immediately — this could be a safety issue
6. Verify the DMZ/firewall between IT and OT zones

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| IoT problems | "DRIP" = Defaults, Rarely patched, Insecure protocols, Physical access |
| SCADA priority | "AIC not CIA" = Availability first, Integrity second, Confidentiality last |
| Purdue Model | "5-4-3.5-3-2-1-0" = Enterprise down to Physical (DMZ at 3.5) |
| OT scanning rule | "PASSIVE ONLY — never active scan SCADA" |
| Modbus port | 502 = "5-0-2 = No security too" |
| RTOS characteristic | "Real-time = Right-time, not Secure-time" |
| IoT mitigation | "Segment, Monitor, Change defaults, Update, Control access" |
| MDM functions | "WRACE" = Wipe, Restrict, Authenticate, Containerize, Encrypt |

---

## 5 Practice Questions

### Question 1
A manufacturing facility uses PLCs running on an isolated network with Modbus protocol. The security team wants to assess vulnerabilities. Which approach is safest?

A) Run Nessus with all plugins against the PLCs  
B) Perform passive traffic analysis on the OT network  
C) Use Nmap with -T5 timing for fast comprehensive scan  
D) Connect PLCs directly to the internet for cloud-based scanning

### Question 2
Which is the PRIMARY security concern with the Modbus protocol?

A) It uses too much bandwidth  
B) It has no built-in authentication or encryption  
C) It only works on wireless networks  
D) It requires expensive licensing

### Question 3
An organization deploys 500 IoT cameras with default credentials. What is the FIRST action to reduce risk?

A) Install antivirus on each camera  
B) Change all default credentials and place cameras on an isolated VLAN  
C) Perform a penetration test against the cameras  
D) Replace all cameras with non-IoT alternatives

### Question 4
In the Purdue Model for ICS architecture, which level serves as the boundary between IT and OT networks?

A) Level 0 (Physical Process)  
B) Level 2 (Supervisory Control)  
C) Level 3.5 (Industrial DMZ)  
D) Level 5 (Enterprise Network)

### Question 5
A hospital has MRI machines running Windows 7 that cannot be patched due to FDA certification requirements. What is the BEST mitigation?

A) Disconnect all MRI machines from the network  
B) Isolate on a segmented network with firewall controls, passive monitoring, and compensating controls  
C) Install third-party antivirus on the MRI machines  
D) Accept the risk without additional controls

---

## Answer Key

**Q1: B)** Passive traffic analysis — active scanning can crash fragile PLCs/SCADA systems.

**Q2: B)** Modbus was designed in 1979 with zero security — no authentication, no encryption.

**Q3: B)** Change defaults + network isolation = immediate risk reduction for IoT devices.

**Q4: C)** Level 3.5 (Industrial DMZ) separates IT (Levels 4-5) from OT (Levels 0-3).

**Q5: B)** Compensating controls for un-patchable medical devices — isolation, monitoring, and layered defense.
