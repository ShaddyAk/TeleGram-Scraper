# Section 25: Mitigating Vulnerabilities

## Section Title & Core Concept

**Core Concept:** Finding a vulnerability is *diagnosis*; *mitigating* it is **treatment**. Mitigation strategies fall into four buckets: **fix it (remediate)**, **work around it (compensating control)**, **isolate it (segment)**, or **accept it (formal sign-off with monitoring)**. The CySA+ exam wants you to pick the *right* mitigation given organizational constraints — patch availability, business impact, regulatory deadline, and asset criticality. *"Just patch it"* is rarely the only correct answer.

---

## Detailed Breakdown

### 1. The Mitigation Spectrum

Think of a leaking pipe in your basement. **Remediation** = replace the pipe. **Mitigation** = wrap it in tape so it leaks less. **Compensating control** = put a bucket under it. **Risk acceptance** = decide the dripping is fine and just check on it weekly. All four are valid responses depending on cost, time, and impact.

| Strategy | Description | When to use |
|---|---|---|
| **Remediation** | Permanent fix — patch, upgrade, code change | Patch exists, change window allows |
| **Mitigation** | Reduce likelihood/impact without fully fixing | Patch unavailable or risky |
| **Transfer** | Insurance, outsourcing | Risk too costly to bear alone |
| **Avoidance** | Stop using the vulnerable feature/system | Risk > benefit |
| **Acceptance** | Formal acknowledgment + monitoring | Cost of fix > expected loss |

### 2. Patch Management (the bread and butter)

Patching is the #1 mitigation. NIST SP 800-40r4 lays out the process:

#### A. Patch Lifecycle
1. **Inventory** — know every asset and its software.
2. **Monitor** — subscribe to vendor advisories, NVD feeds, KEV alerts.
3. **Acquire** — verify authenticity (digital signatures, checksums).
4. **Test** — apply in a non-prod environment, run regression tests.
5. **Deploy** — rolling, staged, or blue-green to limit blast radius.
6. **Verify** — re-scan to confirm closure.
7. **Document** — change ticket, before/after evidence.

#### B. Patch Tooling
- **Microsoft**: WSUS, SCCM/MECM, Intune, Autopatch.
- **Linux**: Spacewalk/Foreman, Red Hat Satellite, Ansible, Chef, Puppet.
- **Cross-platform**: Tanium, BigFix (HCL), Ivanti Patch.
- **Cloud / Container**: image rebuild → blue-green deploy; never patch immutable images in place.

#### C. Patch Scheduling
- **Microsoft Patch Tuesday** = 2nd Tuesday of each month.
- **Out-of-band (OOB)** patches for actively exploited issues.
- **Maintenance windows** must be defined per business unit; emergency patches override.

#### D. Risks of Patching
- **Functional regression** (the patch breaks something).
- **Reboot requirement** during business hours.
- **Driver/firmware incompatibility**.
- **Roll-back plan** is mandatory before any production patch.

### 3. Configuration Management & Hardening

Many vulnerabilities aren't bugs — they're **misconfigurations**. Mitigation = enforce a **secure baseline**.

#### Hardening guides
- **CIS Benchmarks** — most popular, vendor-neutral.
- **DISA STIGs** — US DoD, very strict.
- **Microsoft Security Compliance Toolkit / Baselines**.
- **Vendor-specific** (Cisco, Juniper, AWS Foundational Security Best Practices).

#### Common hardening actions
- Disable unused services / ports.
- Remove or rename default accounts.
- Enforce password complexity / MFA.
- Disable legacy protocols (SMBv1, NTLMv1, SSLv2/v3, TLS 1.0/1.1).
- Apply least-privilege ACLs and group memberships.
- Enable host firewall and HIDS/EDR.
- Configure logging to a central SIEM.
- Set screen-lock and idle-timeout.
- Disable USB / autorun where appropriate.
- Apply Trusted Boot / Measured Boot / Secure Boot.

Tools: **GPO** (Windows), **Ansible / Chef / Puppet / Salt**, **Terraform** for IaC compliance.

### 4. Compensating & Mitigating Controls

When a patch can't be applied (legacy, ICS, tested-and-broke), use **compensating controls**:

| Control | Example use |
|---|---|
| **Network segmentation / VLAN isolation** | Quarantine unpatched ICS PLC |
| **Web Application Firewall (WAF) — virtual patching** | Block exploit pattern at HTTP layer until app is patched |
| **IDS/IPS signatures** | Snort/Suricata rule blocks known exploit traffic |
| **Application allowlisting** (e.g., AppLocker, WDAC) | Stop unknown binaries from running |
| **Disable feature** | Turn off macros, autorun |
| **Restrict access** | ACLs limit who can reach the vulnerable port |
| **Increase monitoring** | Higher-fidelity logging on the unpatched host |
| **Time-of-use restriction** | Use only during scheduled windows |
| **Force MFA / step-up auth** | Reduce credential-based exploitation |

> **Exam hot phrase:** "Cannot patch immediately because of business impact" → look for *compensating control* answer (WAF, segmentation, IPS rule).

### 5. Change Management (so the cure isn't worse than the disease)

ITIL Change Management workflow you'll see on exam:
1. **Request for Change (RFC)** filed.
2. **Change Advisory Board (CAB)** review.
3. **Risk & impact assessment**.
4. **Approval / scheduling**.
5. **Implementation** (with rollback plan).
6. **Post-implementation review**.

Change types:
- **Standard** — pre-approved, low risk, repeatable (e.g., monthly patching).
- **Normal** — requires CAB.
- **Emergency** — bypasses CAB but documented retroactively.

### 6. Specific Vulnerability Mitigations (memorize these matchings)

| Vulnerability | Primary Remediation | Compensating Control |
|---|---|---|
| **SQL Injection** | Parameterized queries / prepared statements | WAF rule, input validation |
| **Cross-Site Scripting (XSS)** | Output encoding, CSP header | WAF, sanitization library |
| **Cross-Site Request Forgery (CSRF)** | Anti-CSRF tokens, SameSite cookies | Re-authentication on sensitive actions |
| **Broken Access Control / IDOR** | Server-side authorization checks | Re-architect, audit logs |
| **Insecure Deserialization** | Avoid native deserialization, allow-list classes | Network segmentation |
| **Buffer Overflow** | Patch / use memory-safe language | DEP, ASLR, stack canaries |
| **Use-After-Free / Race Condition** | Vendor patch | EDR exploit guard |
| **Outdated TLS / Weak Ciphers** | Enable TLS 1.2/1.3 only, strong cipher suites | Disable weak suites at LB |
| **EOL Operating System** | Migrate / upgrade | Air-gap, segmentation, EDR |
| **Default / Weak Credentials** | Change creds, enforce policy, MFA | Account lockout, monitoring |
| **Unpatched RCE (KEV)** | Vendor patch ASAP | Block port at FW, virtual patch |
| **DDoS exposure** | Rate limiting, CDN, anti-DDoS service | Geo-block, scrubbing |

### 7. Threat Hunting & Continuous Verification

Mitigation isn't done after deployment — verify.

- **Re-scan** with the same tool that found it. Confirm finding closed.
- **Threat hunt**: assume the vuln was already exploited — hunt for IoCs.
- **Purple-team validation**: red team retests the exploit path; blue team confirms detections fire.
- **Update detection content**: new SIEM rule, new EDR custom IoC.

### 8. Inhibitors to Remediation (CySA+ favorite phrase)

The exam loves multi-select questions about *why* an org can't just patch:

- **Memorandum of Understanding (MOU)** with partners blocks change.
- **Service-Level Agreement (SLA)** uptime commitment.
- **Operational Level Agreement (OLA)** internal team commitment.
- **Maintenance window** scarcity.
- **Legacy system** with no vendor patch.
- **Proprietary / Custom system** vendor unwilling.
- **Regulatory / Compliance constraints** (FDA-validated medical device must re-cert).
- **Organizational governance** / change-control delays.
- **Business process interruption** — the patch reboots a 24/7 trading server.
- **Degrading functionality** — patch removes a needed feature.

Mnemonic: **"MOSL-LP-RBD"** (Memo, OLA, SLA, Legacy, Proprietary, Regulatory, Business, Degrading) — see cheat sheet below for cleaner version.

### 9. Defense-in-Depth Layers

Mitigation isn't one control; it's stacking. Standard DiD layers:

1. **Physical** — locks, badges, cameras.
2. **Perimeter / Network** — firewalls, IPS, segmentation.
3. **Endpoint** — EDR, AV, host firewall.
4. **Application** — WAF, secure coding, input validation.
5. **Data** — encryption, DLP, masking.
6. **Identity** — MFA, IAM, PAM.
7. **Detection / Response** — SIEM, SOAR, IR plan.
8. **People / Process** — training, policy, governance.

If your patch fails or arrives late, *another* layer must catch the attack — that's resilience.

### 10. Documentation Outputs from Mitigation Work

- **Risk Register** — every accepted/transferred risk recorded.
- **Plan of Action & Milestones (POA&M)** — federal/RMF artifact tracking remediation deadlines.
- **Change records** — auditor evidence.
- **Vulnerability metrics** — MTTR, % closed in SLA.
- **Lessons learned** for the IR / VM playbook.

---

## SOC L1 Analogy

A new CVE drops on Tuesday — **CVE-2026-1111**, RCE in your VPN concentrator, CVSS 9.8, KEV listed within 24 hours. Your mitigation playbook in real time:

1. **Splunk dashboard** confirms 3 concentrators are exposed to the internet.
2. Vendor patch is **48 hours away**. Compensating controls:
   - **Block exploit URI pattern at the WAF / load balancer** (virtual patch).
   - **Add Snort signature** to IDS for known exploit traffic.
   - **Restrict admin interface** to jump-host source IPs only.
   - **Increase log verbosity** on the device, ship to SIEM.
3. While waiting, you **hunt in Wireshark / SIEM** for evidence of pre-existing exploitation (POST requests with shellcode patterns, new outbound C2 to rare destinations).
4. Patch arrives → tested in lab → CAB emergency approval → deployed Saturday 0200 → re-scan confirms closure → WAF rule kept as defense-in-depth.

Every step you took was a documented mitigation: virtual patching, segmentation, monitoring, change management, post-deployment verification. **That sequence — not just "click install patch" — is what CySA+ tests.**

---

## Mnemonics / Cheat Sheet

- **Mitigation Strategies:** **"AAMTA"** → **A**ccept, **A**void, **M**itigate, **T**ransfer, plus *real fix* = **R**emediate. Combined → "**RAMTA**".
- **Patch Lifecycle 7 steps:** **"I Must Always Test, Deploy, Verify, Document"** → **I**nventory, **M**onitor, **A**cquire, **T**est, **D**eploy, **V**erify, **D**ocument.
- **Inhibitors to Remediation (the big 6):** **"MOPS-LB"** → **M**OU, **O**LA / **S**LA, **P**roprietary, **L**egacy, **B**usiness process. Plus *Regulatory* and *Maintenance window* on top.
- **Defense-in-Depth (top→bottom):** **"P-N-E-A-D-I-D-P"** → **P**hysical, **N**etwork, **E**ndpoint, **A**pp, **D**ata, **I**dentity, **D**etect/Respond, **P**eople.
- **Patch Tuesday** = 2nd Tuesday Microsoft.
- **Virtual patching** = WAF or IPS rule that blocks exploit *traffic* without changing the vulnerable code.
- **Compensating control trigger phrase:** *"cannot patch right now"* → segmentation / WAF / IPS / disable feature.
- **CIS / STIG / Microsoft baseline** = the three hardening guide families to memorize.

---

## 5 Practice Questions

**Q1.** A medical device vendor has shipped a Critical patch for a hospital infusion pump, but the device is FDA-validated and any patch must be re-certified, a 6-month process. The pump cannot be unplugged. Which mitigation strategy is MOST appropriate during the wait?
A. Apply the patch immediately and skip recertification
B. Decommission the device permanently
C. Place the device on an isolated VLAN with strict ACLs and increased monitoring
D. Accept the risk with no additional controls

**Q2.** During the CAB meeting, an emergency patch is approved to be deployed within 24 hours. Which document type primarily captures this approval and rollback plan for audit?
A. Risk register entry
B. Request for Change (RFC) with emergency designation
C. Policy statement
D. Service Level Agreement

**Q3.** The security team has identified persistent SQL Injection vulnerabilities in a vendor-supplied ERP application. The vendor refuses to patch for 90 days. Which compensating control will reduce the immediate risk MOST effectively?
A. Disable the database server
B. Deploy a Web Application Firewall (WAF) with signatures for SQLi patterns
C. Mandate quarterly penetration testing
D. Increase end-user awareness training

**Q4.** Which of the following is NOT typically classified as an "inhibitor to remediation" on the CySA+ exam?
A. Memorandum of Understanding with a business partner
B. Service Level Agreement uptime requirement
C. The discovery of a freshly published CVE
D. A legacy system without vendor support

**Q5.** After patching a Critical vulnerability, the SOC re-scans and the finding no longer appears. What is the analyst's NEXT step before formally closing the ticket?
A. Delete the original finding from the database
B. Document the change, retain evidence (scan ID, before/after), and consider a brief threat hunt for prior exploitation
C. Skip documentation since the scan confirms remediation
D. Notify the vendor that no further patches are needed

---

### Answer Key & Detailed Explanations

**Q1 — C. Place the device on an isolated VLAN with strict ACLs and increased monitoring.**
A regulated, business-critical, validated medical device that *cannot* be patched on a normal cadence is the textbook case for **compensating controls**. Network isolation reduces exposure, strict ACLs limit who can reach it, and monitoring detects abuse. Skipping recertification (A) violates FDA regulation. Decommissioning (B) interrupts patient care. Pure acceptance with no controls (D) ignores due care.

**Q2 — B. Request for Change (RFC) with emergency designation.**
Change management captures approvals, scheduling, and rollback plans. Emergency RFCs are the recognized vehicle for fast-tracked but documented changes. A risk register (A) tracks accepted risks, not changes. Policy statements (C) are top-level intent. SLAs (D) define service expectations.

**Q3 — B. Deploy a Web Application Firewall (WAF) with signatures for SQLi patterns.**
A WAF performs **virtual patching** — it inspects HTTP traffic and blocks attack signatures *without* requiring source-code changes. Disabling the database (A) breaks the business. Quarterly pen testing (C) finds bugs but doesn't block exploitation. Awareness training (D) does nothing for an external SQLi attack.

**Q4 — C. The discovery of a freshly published CVE.**
A new CVE *triggers* the remediation process — it isn't an inhibitor. MOUs, SLAs, OLAs, legacy systems, proprietary systems, regulatory constraints, and business process interruptions are the classic inhibitor list.

**Q5 — B. Document the change, retain evidence (scan ID, before/after), and consider a brief threat hunt for prior exploitation.**
Verify *and* document — auditors will ask for proof of remediation. A KEV-listed vulnerability may have been exploited *before* you patched, so a quick threat hunt closes that gap. Deleting findings (A) destroys audit evidence. Skipping documentation (C) violates governance. Notifying the vendor (D) is unrelated to closing your internal ticket.

---

> **Section 25 takeaway for the exam:** When the question describes a constraint (legacy, regulatory, MOU, business impact), look for **compensating controls** (segmentation / WAF / IPS / disable). When it describes a clean environment, prefer **remediation** (patch, upgrade, code fix). Always tie mitigation back to **change management + documentation + verification**.
