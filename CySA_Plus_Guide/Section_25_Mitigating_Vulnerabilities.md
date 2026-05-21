# Section 25: Mitigating Vulnerabilities

---

## Core Concept

Mitigation is the **action you take to reduce or eliminate the risk posed by a discovered vulnerability.** You found the problem — now you fix it. But "fixing" isn't always just patching. Mitigation includes patching, hardening, reconfiguring, compensating, isolating, and sometimes accepting risk with appropriate controls.

---

## Detailed Breakdown

### 1. The Five Mitigation Options

| Option | When to Use | Example |
|--------|-------------|---------|
| **Patch/Remediate** | Fix is available and safe to apply | Install Windows Update |
| **Mitigate (Compensating Control)** | Can't patch, but can reduce risk | Add WAF rule |
| **Accept** | Risk is low, cost exceeds impact | Info finding on test system |
| **Isolate** | Must stay vulnerable but unreachable | Network segmentation for SCADA |
| **Remove/Decommission** | Asset no longer needed | Shut down EOL server |

---

### 2. Patch Management Lifecycle

1. **Identify** — Discover available patches (vendor bulletins, CVE feeds)
2. **Evaluate** — Assess relevance and urgency (CVSS, exploitability)
3. **Test** — Validate in non-production environment
4. **Approve** — Get change management authorization (CAB)
5. **Deploy** — Roll out to production
6. **Validate** — Re-scan, confirm fix

**Mnemonic:** **"I Eat Tacos And Drink Vodka"**

#### Deployment Strategies:

| Strategy | Risk | Speed |
|----------|------|-------|
| Phased/Staged Rollout | Low | Slower |
| Ring Deployment | Low | Moderate |
| Immediate/Emergency | Higher | Fastest |
| Automated | Variable | Fast |

---

### 3. Compensating Controls

**Definition:** Alternative security measures when primary control (patching) isn't feasible.

| Scenario | Compensating Control |
|----------|---------------------|
| Can't patch web server | Deploy WAF rule to block exploit |
| Can't patch internal legacy system | Network segmentation |
| Can't disable SMBv1 | Block port 445 at boundaries |
| Can't fix default credentials | Bastion host with MFA |
| SQL injection, dev needs 3 weeks | WAF + DB monitoring + reduced permissions |
| RDP vulnerability | Disable from internet, require VPN, enable NLA |

**Requirements:** Must meet intent of original control, provide similar protection, be documented.

---

### 4. Configuration Management and Hardening

#### System Hardening Checklist:
- Remove unnecessary services and software
- Disable unused ports
- Apply least privilege
- Enforce strong authentication (MFA)
- Enable logging and auditing
- Disable/rename default accounts
- Change default credentials
- Enable encryption (AES-256 at rest, TLS 1.3 in transit)
- Apply security baselines

#### Security Baselines:

| Baseline | Source | Use Case |
|----------|--------|----------|
| **CIS Benchmarks** | Center for Internet Security | Industry standard |
| **DISA STIGs** | Defense Information Systems Agency | Military/DoD |
| **Microsoft Security Baselines** | Microsoft | Windows-specific |

---

### 5. Network-Based Mitigations

#### Network Segmentation:

| Strategy | How |
|----------|-----|
| VLANs | Layer 2 separation |
| Subnets with ACLs | Layer 3 with access control |
| Firewalls between zones | Dedicated inter-zone control |
| Microsegmentation | Zero-trust per-workload |
| DMZ | Isolated internet-facing zone |
| Air Gap | Complete physical isolation |

#### Virtual Patching:

Using IPS, WAF, or firewall rules to block exploitation at the network layer. The system remains vulnerable but attacks are intercepted.

**Rule:** Virtual patching is TEMPORARY — still need to fix the underlying vulnerability.

---

### 6. Endpoint-Level Mitigations

| Mitigation | Purpose |
|-----------|---------|
| EDR | Detects/responds to endpoint threats |
| HIPS | Blocks exploits at endpoint |
| Application Whitelisting | Only approved apps run |
| Full Disk Encryption | Protects data if device stolen |
| Host-based Firewall | Controls per-host network traffic |

#### Memory Protection Technologies:

| Technology | What It Does |
|-----------|-------------|
| **DEP** | Prevents code execution in data memory |
| **ASLR** | Randomizes memory addresses |
| **Stack Canaries** | Detects buffer overflow |
| **CFI** | Ensures legitimate execution paths |

**Mnemonic:** **"DASC" = "Don't Allow Suspicious Code"**

---

### 7. Mitigation Prioritization

| Priority | Criteria | Timeline |
|----------|----------|----------|
| **P1 Emergency** | Critical + Active exploit + Internet-facing | Hours (0-48h) |
| **P2 Urgent** | High + Public exploit + Important asset | Days (3-7) |
| **P3 Important** | Medium-High + No exploit + Standard asset | Weeks (14-30 days) |
| **P4 Routine** | Medium + Theoretical risk | Months (60-90 days) |
| **P5 Informational** | Low/Info + Minimal impact | Next opportunity |

#### The RACE Model:
- **R**isk Level
- **A**vailability of Fix
- **C**ost of Remediation
- **E**xposure

---

### 8. Change Management

All mitigations must go through change management:

**Request -> Assess Impact -> Approve -> Implement -> Verify -> Document**

**Emergency Changes:** For actively-exploited P1 vulnerabilities, an emergency process shortcuts normal CAB review but requires post-implementation documentation.

---

### 9. Mitigation Validation

| Method | Confirms |
|--------|----------|
| Re-scan with vulnerability scanner | CVE no longer detected |
| Manual verification | Patch level confirmed |
| Penetration test | Can't be exploited |
| Regression testing | Patch didn't break functionality |
| Traffic analysis | Vulnerable protocol gone |

---

### 10. Handling Un-Patchable Systems

**Hierarchy:**
1. BEST: Decommission and replace
2. GOOD: Migrate workload to secure platform
3. ACCEPTABLE: Isolate with compensating controls
4. LAST RESORT: Accept with documentation and monitoring

**Compensating Control Stack:**
- Network: Dedicated VLAN, strict ACLs, no internet
- Monitoring: IDS/IPS watching all traffic
- Access: Bastion host with MFA
- Application: WAF/virtual patching
- Endpoint: Whitelisting, file integrity monitoring
- Process: 90-day reviews, enhanced IR plan

---

## SOC L1 Analogy

**Patch Tuesday Aftermath:**
1. Review Microsoft Security Update Guide
2. Cross-reference with asset inventory — 5 CVEs affect production
3. One zero-day actively exploited (CISA KEV updated)
4. Check Splunk for exploitation signs
5. Find suspicious activity — escalate to incident response
6. After patching, re-scan to confirm
7. Verify compensating controls on un-patchable systems

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| Mitigation Options | "PMAIR" = Patch, Mitigate, Accept, Isolate, Remove |
| Patch Lifecycle | "I Eat Tacos And Drink Vodka" |
| Priority Levels | "Every Urgent Item Requires Immediate" (P1-P5) |
| Compensating Controls | "Same Goal, Different Path" |
| Virtual Patching | "Guard at the Gate" |
| Change Management | "RAAIVD" = Request, Assess, Approve, Implement, Verify, Document |
| RACE Model | Risk, Availability, Cost, Exposure |
| Memory Protections | "DASC" = DEP, ASLR, Stack Canaries, CFI |

### Quick Mitigation Decision Tree:
```
Patch available? -> YES -> Test -> Patch -> Validate
                -> NO  -> Asset needed?
                           -> NO  -> Decommission
                           -> YES -> Isolate + Compensate + Monitor + Document
```

---

## 5 Practice Questions

### Question 1
Internet-facing Apache Struts with CVE-2017-5638 (CVSS 10.0). Dev team needs 3 weeks for upgrade. MOST appropriate IMMEDIATE action?

A) Accept risk and wait 3 weeks  
B) Shut down the web server  
C) Deploy WAF rule to block exploit pattern while dev team works on permanent fix  
D) Remove server from vulnerability scans

### Question 2
Critical patch passed staging tests. What should happen NEXT before production deployment?

A) Deploy immediately  
B) Submit change request and obtain CAB approval  
C) Notify SOC and proceed without authorization  
D) Wait 30 days to observe staging

### Question 3
SCADA system (Windows XP, no patches, can't go offline) has critical RCE vulnerability. MOST appropriate compensating controls?

A) Install antivirus and enable Windows Firewall  
B) Network segmentation, IPS signatures, bastion host with MFA, enhanced monitoring  
C) Accept risk since SCADA isn't targeted  
D) Connect to internet for Windows updates

### Question 4
After patching 500 servers, which validation is MOST comprehensive?

A) Checking patch logs manually on each server  
B) Credentialed vulnerability scan targeting the CVE + functional regression testing  
C) Email admins asking for confirmation  
D) Wait for next month's scan results

### Question 5
Prioritizing remediation: (1) CVSS 9.8, public exploit, CISA KEV, internet-facing VPN; (2) CVSS 7.5, no exploit, internal dev server; (3) CVSS 10.0, PoC only, air-gapped backup; (4) CVSS 4.0, internet-facing marketing site. Fix FIRST?

A) #3 because highest CVSS (10.0)  
B) #1 because it combines critical severity, active exploitation, and internet exposure  
C) #4 because internet-facing  
D) #2 because internal systems are higher priority

---

## Answer Key

**Q1: C)** WAF rule = virtual patching (compensating control while permanent fix is developed).

**Q2: B)** Even after successful testing, formal CAB approval is required before production changes.

**Q3: B)** Comprehensive layered compensating controls for un-patchable critical systems.

**Q4: B)** Credentialed scan confirms CVE resolved + regression testing confirms nothing broke.

**Q5: B)** Critical CVSS + active exploitation (CISA KEV) + internet-facing = highest real-world risk.
