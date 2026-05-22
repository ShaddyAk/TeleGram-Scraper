# Section 27: Network Architecture and Segmentation

## Section Title & Core Concept

**Core Concept:** A flat network is a wildfire — once an attacker is in, nothing stops the spread. **Segmentation** carves the network into smaller, controlled zones so a breach in one zone cannot leap into another. The CySA+ exam tests your ability to **read network diagrams, identify trust boundaries, place security controls (firewalls, IDS/IPS, NAC, jump hosts), and recognize attacker lateral-movement paths** that segmentation should prevent.

---

## Detailed Breakdown

### 1. Why Segmentation Matters

Imagine an apartment building with no walls — one fire and the whole building burns. Network segmentation = the **fire walls** between apartments. Even after a breach, the attacker is contained.

Three segmentation goals: **Reduce attack surface**, **limit blast radius**, and **enforce regulatory scope** (e.g., PCI cardholder data environment must be isolated).

### 2. Levels / Types of Segmentation

| Type | Mechanism | Example |
|---|---|---|
| **Physical** | Separate cables, switches | Dedicated industrial control LAN |
| **Logical (VLAN)** | Tagged frames on one switch fabric | Engineering VLAN 10, Finance VLAN 20 |
| **Layer 3 / Subnetting** | IP subnet boundaries + routers | 10.10.10.0/24 vs 10.10.20.0/24 |
| **Microsegmentation** | Host-based firewalls, SDN policies per workload | VMware NSX, Illumio, AWS security groups |
| **Zero Trust Segmentation** | Identity-aware, per-session policy | Zscaler ZPA, Cloudflare Access |
| **Air-Gap** | No physical connection at all | Classified network, ICS isolated network |

### 3. The Standard Network Zones

Most enterprise diagrams show three or four classic zones:

1. **Untrusted / Internet** — outside world.
2. **DMZ (Demilitarized Zone, aka "screened subnet")** — public-facing services (web, mail relay, DNS) sitting *between* two firewalls. Internet ↔ FW1 ↔ DMZ ↔ FW2 ↔ Internal.
3. **Trusted / Internal LAN** — corporate users and servers.
4. **Restricted / High-Security** — PCI CDE, R&D, ICS — even more isolated.
5. **Out-of-Band (OOB) Management Network** — separate path for admin (SSH/RDP to switches & ILO/iDRAC) so even a compromise of production doesn't reach the management plane.

> **Exam vocabulary update:** The PCI / NIST community now prefers "**screened subnet**" over "DMZ" — but both terms appear on the exam.

### 4. Traffic Direction Vocabulary

| Term | Meaning |
|---|---|
| **North–South (N/S)** | Traffic into or out of the data center / cloud (client ↔ server crossing a perimeter) |
| **East–West (E/W)** | Traffic *between* internal hosts/workloads — the classic lateral-movement path |
| **Ingress** | Coming *into* a network/host |
| **Egress** | Going *out* |

Modern attackers thrive on **east-west** because traditional firewalls only watch **north-south**. Microsegmentation and east-west IDS/EDR are the answer.

### 5. Critical Security Devices in the Architecture

#### A. Firewalls (the gatekeepers)
- **Packet-filtering / Stateless** — looks at L3/L4 headers only.
- **Stateful** — tracks connection state (TCP 3-way handshake), allows reply traffic.
- **Application Layer (L7) / Proxy** — terminates and re-establishes connections, sees full payload.
- **Next-Generation Firewall (NGFW)** — stateful + L7 + IPS + user identity + SSL inspection (Palo Alto, Fortinet, Check Point).
- **Web Application Firewall (WAF)** — HTTP/HTTPS only; blocks SQLi/XSS at app layer (Cloudflare, AWS WAF, ModSecurity).
- **Cloud / Distributed FW** — Security Groups (AWS), NSGs (Azure) — stateful, identity-aware.

#### B. IDS / IPS
- **IDS (Intrusion Detection System)** — passive, monitors and alerts. Lives on **SPAN/TAP**.
- **IPS (Intrusion Prevention System)** — inline, *blocks*. Single point of failure unless HA-paired.
- **HIDS / HIPS** — host-based version (e.g., OSSEC, Wazuh, Defender for Endpoint).
- Detection methods: **signature-based**, **anomaly/behavior-based**, **heuristic**, **stateful protocol analysis**.
- Tools: **Snort**, **Suricata**, **Zeek (Bro)**, **Cisco Firepower**.

#### C. Network Access Control (NAC)
Decides *whether a device can join the network*. Posture checks (AV up to date, OS patched, MDM enrolled). Standards:
- **802.1X** + RADIUS — port-based authentication on switch/wireless.
- **MAC-based** — fallback (weak; spoofable).
- **Captive portal** — typical for guest networks.
- **Agent-based vs agentless**.
Vendors: Cisco ISE, Aruba ClearPass, Forescout.

#### D. Jump Box / Jump Host / Bastion Host
Hardened intermediary that admins must traverse to reach production. Captures every keystroke, enforces MFA, and prevents direct admin access from user workstations. **All admin connections originate from jump boxes — a non-jump source IP for SSH/RDP into prod = red-flag alert.**

#### E. Honeypot / Honeynet / Honeyfile / Honey-token
Decoy systems with no production purpose. Any interaction = malicious by definition (no false positives). Levels:
- **Low-interaction** — fakes services, easy to deploy (Honeyd).
- **High-interaction** — real OS in sandbox, very rich data, risky.
- **Honeynet** — entire decoy network.
- **Canary / Honeytoken** — fake credential or DB row that alerts when used.

Modern variants: deception platforms (Attivo, Illusive, TrapX).

#### F. Proxy Server (Forward & Reverse)
- **Forward proxy** — clients go through it to reach internet (URL filtering, content inspection, caching).
- **Reverse proxy** — sits in front of servers (load balancing, TLS termination, WAF).

#### G. Load Balancer
- Layer 4 (TCP) or Layer 7 (HTTP).
- Algorithms: round-robin, least connections, hash, weighted.
- Provides HA, SSL offload, and a natural choke point for monitoring.

#### H. VPN / Remote Access
- **Site-to-Site VPN** (IPsec, GRE-over-IPsec) connects whole networks.
- **Client VPN / Remote-access** (IPsec, SSL/TLS, WireGuard).
- **SSL VPN** uses TCP 443 (firewall-friendly).
- **Always-On VPN** — tunnel built before user logon.
- **SDP / ZTNA** — modern replacement: per-app, identity-driven (Zscaler, Cloudflare Access, Tailscale).

### 6. Software-Defined Networking (SDN) and SD-WAN

- **SDN** decouples the *control plane* (decisions) from the *data plane* (forwarding). A central controller pushes flow rules via OpenFlow.
- **SD-WAN** uses SDN concepts to combine multiple WAN links (MPLS + broadband + LTE) with policy-based routing — common in branch offices.
- **NFV (Network Function Virtualization)** runs network appliances as VMs/containers.
- **SASE (Secure Access Service Edge)** = SD-WAN + cloud-delivered security stack (SWG + CASB + ZTNA + FWaaS).

SDN security wins: dynamic policy, microsegmentation, automated quarantine. SDN risks: controller compromise = entire network compromise.

### 7. Network Address Translation (NAT) / PAT

- **NAT** maps internal RFC1918 addresses to public IPs.
- **PAT** (Port Address Translation, aka NAT overload) — many internal hosts share one public IP via different ports.
- NAT is **NOT a security control** — it's an addressing trick. Don't fall for that on the exam. (However, it does provide *implicit* inbound filtering.)

### 8. The Three RFC1918 Private Ranges (must memorize)
- **10.0.0.0/8**
- **172.16.0.0/12** (172.16.0.0 – 172.31.255.255)
- **192.168.0.0/16**

Plus **169.254.0.0/16** (APIPA — host couldn't get DHCP) and **127.0.0.0/8** (loopback).

### 9. Wireless Architecture

- **WPA3-Enterprise** — current best, uses 802.1X.
- **WPA2-Enterprise** still common; WPA-PSK only for small networks.
- **Enterprise wireless** = controllers + thin APs + RADIUS.
- **Rogue AP detection** — wireless IDS (WIDS) feature.
- **Evil Twin** attack — attacker spoofs your SSID, captures creds.
- **Bluetooth** attacks: bluejacking, bluesnarfing, BlueBorne.

### 10. Out-of-Band (OOB) Management Network

- Dedicated, isolated network for admin access (separate switches, VLANs unreachable from prod).
- Admin access via console servers, IPMI, iDRAC, ILO, KVM-over-IP.
- Management traffic *never* shares broadcast domain with user traffic.
- During an incident, an attacker who owns prod still cannot reach the OOB plane.

### 11. Network Diagrams — What CySA+ Wants You to See

When the exam shows a diagram:
1. **Trust boundaries** — every line crossing one needs a control (FW/IDS).
2. **Single firewall vs dual firewall DMZ** — dual is more secure (different vendors = "screened subnet").
3. **IDS placement** — outside FW (sees attacks) vs inside (sees what got through). Best practice = both.
4. **Choke points** — places to monitor — DMZ ingress, internal SPAN, egress proxy.
5. **Forgotten paths** — VPN concentrator, vendor B2B link, dev-to-prod flow.

### 12. Lateral Movement & Microsegmentation

Once an attacker pivots into the network, they want to move east-west: SMB to fileserver, RDP to admin workstation, Kerberos to DC. **Microsegmentation** (host-firewall, SDN policies) blocks unexpected E-W flows. Examples:
- **Block SMB between user workstations** — there's almost no business reason for it.
- **Allow RDP only from jump host range**.
- **Block PowerShell remoting except from defined admin pool**.

### 13. Cloud Network Concepts (preview to Section 35/37)
- **VPC / VNet** — virtual private cloud network in AWS / Azure.
- **Subnets** — public (route to IGW) vs private.
- **Security Groups** — stateful, attached to instance.
- **NACLs** — stateless, attached to subnet.
- **Transit Gateway / Hub-and-Spoke** for multi-VPC connectivity.
- **Service endpoints / PrivateLink** — keep traffic off public internet.

---

## SOC L1 Analogy

**Splunk alert:** *"Workstation WS-37 (10.20.5.42) initiated SMB connection to file server FS-01 (10.20.20.10) — but WS-37 is in the Marketing VLAN and FS-01 is in the Finance VLAN."*

1. You confirm the design: marketing should NEVER reach finance file shares. The traffic crossed a trust boundary that should have been blocked.
2. **Wireshark** the SPAN port — confirm SMBv2 negotiation; you see auth as user `mkt\jdoe` attempting to enumerate `\\FS-01\C$`.
3. Cross-check **NAC logs** — is WS-37 actually owned by jdoe or did someone connect a rogue device?
4. Check **jump host logs** — was this admin work? No.
5. **MITRE ATT&CK**: T1021.002 (SMB/Windows Admin Shares) under Lateral Movement.
6. **Containment**: NAC posture-check fails → quarantine VLAN; firewall rule between Marketing and Finance VLANs hardened; HIDS rule added on FS-01 to alert on cross-VLAN auth attempts.

That investigation depends entirely on segmentation. In a flat network you'd never have detected the lateral movement; you'd just see a successful file-share access.

---

## Mnemonics / Cheat Sheet

- **Three RFC1918 ranges:** "**10 / 172.16–31 / 192.168**" → "**10/12/16**" pattern (slash sizes).
- **DMZ = "Demilitarized Zone" / "Screened Subnet"** — both names.
- **Dual-firewall DMZ:** "**Different vendors, different rules, defense in depth**" → "DDD."
- **N–S vs E–W:** "**N**orth = **N**etwork edge; **E**ast = **E**veryone else (peers)."
- **IDS vs IPS:** **D**etect (passive) vs **P**revent (inline). "**D = quiet, P = punch**."
- **NAC standard:** "**802.1X = port-based, RADIUS-backed**."
- **Jump box / bastion** = "**single hardened doorway**" to admin tier.
- **Honeypot rule:** "**Any interaction = malicious**" (low FP rate).
- **NAC posture checks:** **AV-Patch-OS-MDM** → "**A**ntivirus, **P**atch level, **O**S version, **M**DM enrollment."
- **OOB management** = "**out-of-band, out-of-bounds for attackers**."
- **SDN three planes:** "**Application / Control / Data**" → "**ACD = All Controllers Direct**."

---

## 5 Practice Questions

**Q1.** A SOC analyst is reviewing a network diagram. The CFO's workstation is on the same VLAN as the receptionist, and a successful phishing attack on the receptionist gave an attacker direct SMB access to finance shares. Which control would have BEST prevented the lateral movement?
A. A more aggressive spam filter
B. Network segmentation between user departments and finance resources
C. Disabling Wireshark on user workstations
D. Implementing a longer password policy

**Q2.** Which placement of an Intrusion Detection System provides visibility into attacks that successfully traverse the perimeter firewall?
A. On the public internet outside the firewall only
B. On a SPAN port inside the trusted network behind the firewall
C. On the management out-of-band network
D. On a dedicated honeynet

**Q3.** An organization is designing a high-security architecture for cardholder data and wants to ensure that even compromise of the corporate user network cannot pivot into the CDE. Which combination is MOST appropriate?
A. Single shared VLAN with a host firewall on each server
B. Dedicated DMZ alongside the user network
C. Physically isolated CDE with a screened subnet, NGFW, and microsegmentation between application tiers
D. Same broadcast domain with stricter switch port security

**Q4.** During an investigation, an analyst notices an interactive RDP session into a domain controller from a regular user laptop, bypassing the defined jump host. Which architectural control is the BEST mitigation going forward?
A. Disable RDP on the domain controller
B. Restrict RDP access to the DC to only the jump-host range and require MFA
C. Move the DC to the DMZ
D. Add the user's IP to a permanent allowlist

**Q5.** Which statement BEST describes the relationship between SDN and microsegmentation?
A. SDN uses dedicated cabling for each microsegment
B. SDN allows policies to be centrally defined and enforced per workload, enabling microsegmentation at scale
C. Microsegmentation requires removing SDN to function
D. They are mutually exclusive technologies

---

### Answer Key & Detailed Explanations

**Q1 — B. Network segmentation between user departments and finance resources.**
The flat-network problem is the entire scenario. Segmentation (VLANs, ACLs, firewall rules, microsegmentation) blocks east-west traffic between zones. Spam filters (A) reduce the *initial* phishing risk but don't stop lateral movement after a click. Disabling Wireshark (C) doesn't help (and isn't a real control). Longer passwords (D) wouldn't have stopped the post-compromise SMB.

**Q2 — B. On a SPAN port inside the trusted network behind the firewall.**
Inside placement reveals what *got past* the firewall — the most operationally valuable view. Outside-only (A) shows you all the noise the firewall already blocks. OOB (C) carries no production traffic. A honeynet (D) is a deception construct, not a general visibility point. Best practice is *both* outside and inside; given the question's specific ask, the inside placement is correct.

**Q3 — C. Physically isolated CDE with a screened subnet, NGFW, and microsegmentation between application tiers.**
PCI DSS scope reduction is achieved by isolating the CDE. Combining physical isolation, screened-subnet DMZ for any necessary public-facing component, an NGFW for L7/IPS, and microsegmentation between web/app/DB tiers gives layered defense. A flat shared VLAN (A) violates segmentation. A DMZ alongside user network (B) doesn't isolate the CDE itself. Switch port security (D) is endpoint-level and insufficient.

**Q4 — B. Restrict RDP access to the DC to only the jump-host range and require MFA.**
Bastion/jump-host architecture forces all admin traffic through a hardened, monitored host. Combining IP restriction with MFA closes the gap. Disabling RDP entirely (A) breaks legitimate admin work. Moving the DC to the DMZ (C) is a textbook *worse* answer — DCs belong inside, never in the DMZ. Permanent user-IP allowlists (D) are the wrong direction; they perpetuate the problem.

**Q5 — B. SDN allows policies to be centrally defined and enforced per workload, enabling microsegmentation at scale.**
SDN's central controller distributes flow rules dynamically — perfect for per-workload firewalling without re-cabling. (A) confuses SDN with physical separation. (C) and (D) are factually wrong; SDN and microsegmentation are complementary.

---

> **Section 27 takeaway for the exam:** Memorize the three RFC1918 ranges. Know dual-firewall vs single-firewall DMZ. Internalize **N-S vs E-W** and why microsegmentation matters. **Jump host + MFA** is the answer to almost any "how do I protect admin access" question. Honeypot interaction is *always* malicious. And remember: **NAT is not security**.
