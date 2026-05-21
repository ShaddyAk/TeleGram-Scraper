# Section 27: Network Architecture and Segmentation

---

## Core Concept

Network architecture is HOW your network is designed, and segmentation is HOW you divide it into isolated zones to limit damage when (not if) a breach occurs. Good architecture is your **immune system** — it doesn't stop all infection, but it prevents it from spreading everywhere.

**ELI5:** Think of a submarine. It has watertight compartments. If one compartment floods, the rest stay dry. Network segmentation is building those watertight doors in your network.

---

## Detailed Breakdown

### 1. Defense-in-Depth Architecture

**Principle:** Never rely on a single layer of security. Stack multiple controls so if one fails, others still protect.

```
Layer 1: Physical Security (locks, cameras)
Layer 2: Network Security (firewalls, IDS/IPS, segmentation)
Layer 3: Host Security (endpoint protection, hardening)
Layer 4: Application Security (input validation, WAF)
Layer 5: Data Security (encryption, DLP, access controls)
Layer 6: Policies & Procedures (governance, training)
```

---

### 2. Network Zones

| Zone | Purpose | Trust Level | Example |
|------|---------|-------------|---------|
| **Internet** | External untrusted network | None | Public internet |
| **DMZ** | Buffer between internet and internal | Low | Web servers, email gateways |
| **Internal/Corporate** | Standard business operations | Medium | Workstations, printers |
| **Management** | Network device administration | High | Switch/router management interfaces |
| **Server/Data Center** | Critical infrastructure | High | Databases, application servers |
| **Restricted/Sensitive** | Highest-value assets | Very High | PCI data, R&D, executive systems |
| **Guest** | Visitor access | None (isolated) | WiFi for visitors |
| **OT/SCADA** | Industrial control systems | Isolated | Manufacturing, utilities |

---

### 3. DMZ (Demilitarized Zone)

**ELI5:** The DMZ is like a reception area in a building. Visitors (internet traffic) can come into the reception area, but they can't walk straight into the offices (internal network).

**Architecture:**
```
Internet <--[Firewall 1]--> DMZ <--[Firewall 2]--> Internal Network
```

**What goes in the DMZ:**
- Web servers (public-facing)
- Email gateways
- DNS servers (external-facing)
- Reverse proxies
- VPN concentrators

**Rule:** DMZ servers should NEVER have direct, unfiltered access to the internal network.

---

### 4. Segmentation Strategies

| Method | Layer | How It Works | Granularity |
|--------|-------|-------------|-------------|
| **VLANs** | Layer 2 | Separate broadcast domains on same physical switch | Moderate |
| **Subnets + ACLs** | Layer 3 | Separate IP ranges with router access lists | Moderate |
| **Firewalls** | Layer 3-7 | Dedicated security devices between zones | High |
| **Microsegmentation** | Layer 3-7 | Software-defined per-workload isolation | Very High |
| **Air Gap** | Physical | Complete physical separation (no connection) | Maximum |
| **SDN** | Virtual | Software-defined networking controls | Flexible |

#### Microsegmentation:
- Zero-trust approach at the workload level
- Each server/container gets its own security policy
- East-west traffic (server-to-server) is controlled
- Tools: VMware NSX, Illumio, Cisco ACI

**Traditional segmentation** = Controls NORTH-SOUTH traffic (in/out of zones)
**Microsegmentation** = Controls EAST-WEST traffic (lateral movement within zones)

---

### 5. Zero Trust Architecture

**Core Principle:** "Never trust, always verify." No user, device, or connection is trusted by default — even if they're inside the network.

**Zero Trust Pillars:**

| Pillar | Principle |
|--------|-----------|
| **Verify Explicitly** | Always authenticate and authorize based on all data points |
| **Least Privilege** | Limit access to the minimum needed |
| **Assume Breach** | Minimize blast radius, segment access, verify end-to-end |

**Implementation:**
- Strong identity verification (MFA everywhere)
- Device health checks before granting access
- Microsegmentation
- Continuous monitoring and validation
- Encrypt all traffic (even internal)
- Context-aware access policies

---

### 6. Network Security Devices

| Device | Function | Placement |
|--------|----------|-----------|
| **Firewall** | Filters traffic based on rules (L3-L7) | Between zones |
| **IDS** | Detects threats (passive, alerts only) | SPAN/TAP port |
| **IPS** | Detects AND blocks threats (inline) | Inline between zones |
| **WAF** | Protects web applications specifically | In front of web servers |
| **Proxy Server** | Intermediary for outbound web traffic | Between users and internet |
| **Reverse Proxy** | Intermediary for inbound web traffic | In front of web servers |
| **Load Balancer** | Distributes traffic across servers | In front of server farm |
| **NAC** | Controls network admission based on device health | At network edge/access layer |
| **Jump Box/Bastion Host** | Single controlled access point to sensitive zones | Between admin and management zone |

---

### 7. Firewall Types

| Type | What It Inspects | Intelligence |
|------|-----------------|-------------|
| **Packet Filter** | IP, port, protocol (headers only) | Basic |
| **Stateful Inspection** | Tracks connection state (new/established/related) | Moderate |
| **Application Layer (Proxy)** | Full application content (Layer 7) | High |
| **Next-Generation (NGFW)** | Application awareness + IPS + SSL inspection + threat intelligence | Very High |

---

### 8. Network Access Control (NAC)

**Purpose:** Only allow healthy, compliant devices onto the network.

**NAC Checks:**
- Is antivirus installed and updated?
- Is the OS patched?
- Is the device corporate-managed?
- Is disk encryption enabled?
- Is the user authorized for this network segment?

**If device fails:** Quarantine VLAN (limited access to get remediation resources only)

**802.1X:** Port-based network access control standard. Device must authenticate before the switch port activates.

---

### 9. Traffic Flow Concepts

| Direction | Description | Example |
|-----------|-------------|---------|
| **North-South** | Traffic entering/leaving the network (perimeter) | User to internet, internet to DMZ |
| **East-West** | Traffic moving laterally within the network | Server to server, workstation to DC |
| **Ingress** | Traffic coming IN to the network | Inbound from internet |
| **Egress** | Traffic going OUT of the network | Outbound to internet |

**Key CySA+ Point:** Most modern attacks focus on EAST-WEST movement (lateral movement after initial breach). Traditional perimeter defenses only see NORTH-SOUTH.

---

### 10. Network Monitoring Architecture

| Component | Purpose | Placement |
|-----------|---------|-----------|
| **SPAN/Mirror Port** | Copies traffic to monitoring tool | Switch |
| **Network TAP** | Physical device that copies traffic (passive) | Between devices |
| **NetFlow/sFlow** | Metadata about traffic flows (not full packets) | Routers/switches |
| **Full Packet Capture** | Records every byte of traffic | Critical segments |
| **SIEM** | Centralizes and correlates all log sources | Central server |

**SOC L1 Analogy:** Your Wireshark captures come from SPAN ports or TAPs. Your Splunk gets NetFlow data and logs from all zones. Together they give you full visibility.

---

### 11. Secure Network Design Principles

| Principle | Description |
|-----------|-------------|
| **Least Privilege** | Only allow necessary traffic between zones |
| **Default Deny** | Block everything, then explicitly allow what's needed |
| **Fail Secure** | If a firewall fails, it should block all traffic (not allow all) |
| **Defense in Depth** | Multiple layers, not single point of protection |
| **Separation of Duties** | Different teams manage different zones |
| **Implicit Deny** | Last rule on any ACL should deny all unmatched traffic |

---

## SOC L1 Analogy

**Scenario:** Alert — "Lateral movement detected: Server in DMZ communicating with internal database on port 3306."

Your analysis:
1. DMZ server should NEVER directly contact internal databases (architecture violation)
2. Check if this is a misconfigured application or an attacker
3. If the DMZ server was compromised (e.g., via web exploit), attacker is pivoting internally
4. Firewall between DMZ and internal should have blocked this — check rule set
5. Isolate the DMZ server, investigate the internal database for compromise

**This is why segmentation matters — it should have stopped this. Finding the gap is your job.**

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| Network zones order | "I Do Investigate, Manage Sensitive Restricted Guests On-site" (Internet, DMZ, Internal, Management, Sensitive, Restricted, Guest, OT) |
| Zero Trust | "Never Trust, Always Verify, Assume Breach" |
| North-South vs East-West | "NS = Perimeter, EW = Lateral" |
| Firewall types progression | "PSAN" = Packet, Stateful, Application, Next-Gen (increasing intelligence) |
| DMZ rule | "Public in front, private behind, nothing goes straight through" |
| NAC purpose | "Healthy devices only — sick ones go to quarantine" |
| Default deny | "Block everything first, then poke specific holes" |
| 802.1X | "Port locked until you prove yourself" |

---

## 5 Practice Questions

### Question 1
An organization discovers that a compromised web server in the DMZ has been communicating directly with the internal database server. Which security architecture failure allowed this?

A) Missing antivirus on the web server  
B) Lack of proper network segmentation between DMZ and internal zones  
C) Failure to implement HTTPS on the web server  
D) Missing intrusion detection system

### Question 2
Which network traffic direction is MOST associated with lateral movement after initial compromise?

A) North-South  
B) East-West  
C) Ingress  
D) Egress

### Question 3
An organization wants to implement an architecture where no user or device is trusted by default, even those inside the corporate network. Which approach does this describe?

A) Defense in Depth  
B) Zero Trust Architecture  
C) DMZ Implementation  
D) VLAN Segmentation

### Question 4
A corporate device fails a NAC health check because its antivirus definitions are outdated. What should happen?

A) The device is permanently banned from the network  
B) The device is placed on a quarantine VLAN with access only to remediation resources  
C) The device is given full network access with a warning  
D) The user's account is disabled

### Question 5
Which segmentation approach provides the MOST granular control over server-to-server (east-west) traffic?

A) VLAN segmentation  
B) DMZ architecture  
C) Microsegmentation  
D) Subnet-based ACLs

---

## Answer Key

**Q1: B)** DMZ should never have direct access to internal networks — this is a segmentation failure.

**Q2: B)** East-West = lateral movement within the network (server-to-server, workstation-to-DC).

**Q3: B)** Zero Trust = "Never trust, always verify" — no implicit trust for any device/user.

**Q4: B)** NAC quarantine VLAN — limited access to get updates/remediation, not full access or permanent ban.

**Q5: C)** Microsegmentation controls east-west traffic at the individual workload level (most granular).
