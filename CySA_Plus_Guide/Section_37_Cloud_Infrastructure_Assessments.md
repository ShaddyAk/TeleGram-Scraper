# Section 37: Cloud Infrastructure Assessments

---

## Core Concept

Cloud infrastructure assessments evaluate the security posture of cloud environments — identifying misconfigurations, excessive permissions, unencrypted data, and compliance gaps specific to cloud platforms (AWS, Azure, GCP). Unlike traditional on-prem assessments, cloud assessments focus on configuration and identity rather than network perimeters.

---

## Detailed Breakdown

### 1. Why Cloud Assessments Are Different

| Traditional (On-Prem) | Cloud |
|-----------------------|-------|
| Physical network perimeter | Software-defined perimeter |
| Static infrastructure | Dynamic, ephemeral resources |
| Network scanning (Nmap) | API and configuration assessment |
| Firewall rules | Security groups, NACLs, IAM policies |
| Physical access controls | Identity-based access |
| Fixed asset inventory | Auto-scaling, containers, serverless |

---

### 2. Common Cloud Misconfigurations (Top Findings)

| Misconfiguration | Risk | Example |
|-----------------|------|---------|
| **Public storage buckets** | Data breach | S3 bucket with public ACL exposing customer data |
| **Overly permissive IAM** | Privilege escalation | IAM policy with `"Action": "*", "Resource": "*"` |
| **Unencrypted storage** | Data exposure | EBS volumes without encryption enabled |
| **Open security groups** | Unauthorized access | SSH (22) or RDP (3389) open to 0.0.0.0/0 |
| **Missing logging** | No audit trail | CloudTrail disabled or logs not retained |
| **Default VPC usage** | Flat network | All resources in one default VPC without segmentation |
| **Exposed access keys** | Account takeover | AWS keys committed to public GitHub repo |
| **Missing MFA** | Account compromise | Root account without MFA enabled |
| **Unrestricted egress** | Data exfiltration | Security groups allowing all outbound traffic |
| **Snapshot sharing** | Data leakage | EBS/RDS snapshots shared publicly |

---

### 3. Cloud Assessment Tools

| Tool | Type | What It Does |
|------|------|-------------|
| **AWS Config** | Native | Continuously monitors AWS resource configurations |
| **AWS Security Hub** | Native | Aggregates findings from multiple AWS security services |
| **AWS Inspector** | Native | Vulnerability scanning for EC2 and containers |
| **Azure Security Center / Defender** | Native | Posture management and threat protection |
| **GCP Security Command Center** | Native | Asset inventory and vulnerability findings |
| **Prowler** | Open-source | AWS/Azure/GCP security auditing tool |
| **ScoutSuite** | Open-source | Multi-cloud security auditing |
| **Checkov** | Open-source | IaC security scanning |
| **CloudSploit** | Open-source | Cloud misconfiguration detection |
| **Prisma Cloud (Palo Alto)** | Commercial | CNAPP — full cloud security platform |

---

### 4. Cloud Assessment Methodology

```
1. Scope Definition -> 2. Identity Assessment -> 3. Network Assessment ->
4. Data Assessment -> 5. Compute Assessment -> 6. Logging Assessment ->
7. Compliance Check -> 8. Report & Remediate
```

**Step-by-step:**

| Step | What to Assess |
|------|----------------|
| **1. Scope** | Which accounts/subscriptions/projects? What frameworks to assess against? |
| **2. Identity (IAM)** | Users, roles, policies, MFA, key rotation, root account security |
| **3. Network** | VPCs, security groups, NACLs, public IPs, VPN connections, peering |
| **4. Data** | Encryption at rest, encryption in transit, backup policies, access logs |
| **5. Compute** | Instance patching, image hardening, container security, serverless permissions |
| **6. Logging** | CloudTrail/Activity Logs enabled, retention, alerting configured |
| **7. Compliance** | CIS Benchmarks, SOC 2, PCI-DSS, HIPAA — framework-specific checks |
| **8. Report** | Findings, risk ratings, remediation steps, executive summary |

---

### 5. IAM Assessment (The Most Critical)

**What to check:**

| Check | Why It Matters |
|-------|---------------|
| Root/Owner account usage | Should NEVER be used for daily operations |
| MFA on all users | Prevents credential-based attacks |
| Unused credentials | Stale keys = increased attack surface |
| Overly permissive policies | `*:*` policies = no access control |
| Cross-account access | Unexpected trust relationships |
| Service account keys | Should be rotated, minimally privileged |
| Password policy | Complexity, rotation, reuse prevention |
| Conditional access | IP restrictions, time-based, device-based |

**Dangerous IAM Policy Example:**
```json
{
  "Effect": "Allow",
  "Action": "*",
  "Resource": "*"
}
```
This grants GOD MODE — full access to everything. Never acceptable except for break-glass accounts.

---

### 6. Network Assessment in Cloud

| Component | What to Check | Risk |
|-----------|--------------|------|
| **Security Groups** | Inbound rules with 0.0.0.0/0 | Exposes services to entire internet |
| **NACLs** | Stateless rules at subnet level | Overly permissive = bypasses intent |
| **Public IPs/EIPs** | Resources with direct internet exposure | Unnecessary public exposure |
| **VPC Peering** | Connections to other VPCs/accounts | Unexpected lateral paths |
| **Transit Gateway** | Hub-and-spoke routing | Central point of failure/compromise |
| **VPN/Direct Connect** | Hybrid connections to on-prem | Bridge between cloud and corporate |
| **Flow Logs** | Network traffic visibility | Disabled = blind spot |
| **Load Balancers** | TLS configuration, WAF attachment | Weak TLS, missing protections |

---

### 7. Data Security Assessment

| Check | Finding |
|-------|---------|
| **S3/Blob/GCS buckets** | Public access? Encryption? Versioning? Access logging? |
| **Database encryption** | RDS/SQL encryption at rest enabled? |
| **Backup encryption** | Snapshots/backups encrypted? |
| **KMS key management** | Who has access to encryption keys? Key rotation? |
| **Data classification** | Is sensitive data identified and tagged? |
| **Cross-region replication** | Data residency compliance |
| **Lifecycle policies** | Data retention/deletion automation |

---

### 8. CIS Cloud Benchmarks

**CIS provides specific benchmarks for each cloud provider:**

| Benchmark | Sections |
|-----------|----------|
| **CIS AWS Foundations** | IAM, Logging, Monitoring, Networking, Storage |
| **CIS Azure Foundations** | IAM, Security Center, Storage, Networking, VMs |
| **CIS GCP Foundations** | IAM, Logging, Networking, VMs, Storage, Cloud SQL |

**Assessment tools (Prowler, ScoutSuite) map directly to CIS benchmark controls.**

---

### 9. Cloud Penetration Testing Rules

**Important:** Cloud providers have specific rules about penetration testing:

| Provider | Rules |
|----------|-------|
| **AWS** | No prior approval needed for most services (EC2, RDS, Lambda, etc.). DoS testing NOT allowed. |
| **Azure** | No prior approval needed. Must follow Rules of Engagement. |
| **GCP** | No prior approval needed. Don't violate ToS. |

**What's always prohibited:**
- DoS/DDoS testing
- DNS zone walking against provider DNS
- Port flooding
- Testing other customers' resources
- Social engineering cloud provider staff

---

### 10. Continuous Cloud Monitoring

| What to Monitor | Tool/Method |
|----------------|-------------|
| Configuration changes | AWS Config Rules, Azure Policy, GCP Organization Policies |
| API activity | CloudTrail, Activity Logs, Cloud Audit Logs |
| Network traffic | VPC Flow Logs, NSG Flow Logs |
| Threat detection | GuardDuty, Azure Sentinel, SCC |
| Compliance drift | CSPM tools with continuous scanning |
| Cost anomalies | Billing alerts (could indicate crypto mining) |
| Identity anomalies | Impossible travel, unusual API calls |

---

## SOC L1 Analogy

**Scenario:** CSPM tool alerts: "S3 bucket 'company-backups-prod' changed to public access."

1. **Immediate check:** Was this intentional? (Check change management tickets)
2. **CloudTrail:** Who made the change? What IAM identity? From what IP?
3. **Assess exposure:** What data was in the bucket? How long was it public?
4. **Remediate:** Remove public access immediately
5. **Investigate:** Was this a misconfiguration or a compromised account?
6. **Prevent:** Add AWS Config rule to auto-remediate public bucket changes

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| Assessment order | "SINDLCR" = Scope, Identity, Network, Data, Logging, Compliance, Report |
| #1 cloud finding | "Public buckets ruin companies" |
| IAM dangerous policy | "Star-star = God mode = never acceptable" |
| Security Group risk | "0.0.0.0/0 = open to the world" |
| CIS Benchmarks | "CIS = Cloud security checklist" |
| Cloud pentest rules | "No DoS, no other tenants, stay in scope" |
| Root account rule | "Root = Emergency only, always MFA" |
| CSPM purpose | "CSPM = Is my cloud configured correctly?" |

---

## 5 Practice Questions

### Question 1
A cloud security assessment reveals an IAM policy attached to a developer's account with `"Action": "*", "Resource": "*"`. What is the security concern?

A) The policy is too restrictive for a developer  
B) The policy grants unrestricted access to all cloud resources (principle of least privilege violation)  
C) This is the recommended configuration for developers  
D) The policy only applies to read operations

### Question 2
During a cloud assessment, an analyst discovers VPC Flow Logs are disabled on all production VPCs. What is the impact of this finding?

A) Increased cloud costs  
B) No visibility into network traffic patterns, making threat detection and forensics impossible  
C) Improved performance due to reduced logging overhead  
D) Automatic compliance with PCI-DSS

### Question 3
A CSPM tool detects that an RDS database instance has encryption at rest DISABLED and is publicly accessible. Which should be addressed FIRST?

A) Enable encryption at rest  
B) Remove public accessibility  
C) Both are equal priority  
D) Neither — RDS is managed so the provider handles security

### Question 4
An organization wants to continuously ensure that no S3 buckets are ever made public. Which AWS service can automatically detect AND remediate this?

A) AWS GuardDuty  
B) AWS Config Rules with auto-remediation  
C) AWS CloudTrail  
D) AWS Inspector

### Question 5
Which open-source tool performs comprehensive security auditing across AWS, Azure, and GCP environments aligned with CIS Benchmarks?

A) Nmap  
B) Prowler  
C) Wireshark  
D) Metasploit

---

## Answer Key

**Q1: B)** `*:*` = full admin access to everything. Violates least privilege — developers should only have permissions for their specific resources and actions.

**Q2: B)** Without Flow Logs, you cannot see network traffic patterns — cannot detect data exfiltration, lateral movement, or perform forensic investigations.

**Q3: B)** Public accessibility = immediate exposure risk (anyone can attempt to connect). Encryption protects data at rest but public access is the more urgent threat vector.

**Q4: B)** AWS Config Rules can detect configuration changes (bucket made public) and trigger automatic remediation (Lambda function to remove public access).

**Q5: B)** Prowler is an open-source multi-cloud security auditing tool that maps findings to CIS Benchmarks and other compliance frameworks.
