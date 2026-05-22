# Section 37: Cloud Infrastructure Assessments

## Section Title & Core Concept

**Core Concept:** Once you've moved to the cloud (Section 35) you must continuously *assess* it — find misconfigurations, vulnerable workloads, exposed data, leaked credentials, and identity sprawl. CySA+ tests your fluency with the **CSPM / CWPP / CIEM / CNAPP** alphabet soup, the **native cloud assessment services** (AWS Inspector, Config, GuardDuty, Macie; Azure Defender for Cloud; GCP SCC), and the **techniques and benchmarks** (CIS, CSA CCM, CSA STAR) used to evaluate cloud posture.

---

## Detailed Breakdown

### 1. Why Cloud Assessments Differ from On-Prem

A traditional vulnerability scan walks subnets and probes IPs. In the cloud:

- **Resources are ephemeral** — VMs may live for minutes; containers seconds.
- **Configuration is the new perimeter** — most cloud breaches are *misconfigurations*, not memory corruption.
- **APIs are the attack surface** — the control plane (cloud APIs) and the data plane (workload network) are *both* targets.
- **IAM is everywhere** — over-permissive roles and unused credentials are massive exposure.
- **Multi-cloud reality** — assessments must work across AWS, Azure, GCP, OCI, sometimes alongside on-prem.

### 2. The Cloud Security Tool Family Tree

| Acronym | Full Name | Focus |
|---|---|---|
| **CSPM** | Cloud Security Posture Management | Misconfiguration of cloud services |
| **CWPP** | Cloud Workload Protection Platform | Runtime protection of VMs/containers/serverless |
| **CIEM** | Cloud Infrastructure Entitlement Management | Identity & permissions over-privilege |
| **CNAPP** | Cloud-Native Application Protection Platform | Convergence of CSPM + CWPP + CIEM + IaC scanning + DSPM |
| **DSPM** | Data Security Posture Management | Where sensitive data lives, who can access it |
| **CASB** | Cloud Access Security Broker | Sanctioned/unsanctioned SaaS visibility & control |
| **SSPM** | SaaS Security Posture Management | Misconfig of SaaS apps (M365, Salesforce, GitHub) |
| **KSPM** | Kubernetes Security Posture Management | K8s cluster misconfig |
| **ASPM** | Application Security Posture Management | Aggregates AppSec findings |

Vendors: **Wiz, Prisma Cloud (Palo Alto), Orca, Lacework, CrowdStrike Falcon Cloud, Microsoft Defender for Cloud, AWS Security Hub, Aqua, Sysdig, Snyk, Tenable Cloud Security, Check Point CloudGuard, Trend Vision One.**

### 3. Native Cloud Assessment Services

#### AWS
- **AWS Config** — resource state + compliance rules.
- **AWS Security Hub** — aggregator of findings (Config, GuardDuty, Inspector, Macie, third-party).
- **GuardDuty** — threat detection (CloudTrail, VPC flow, DNS analysis, EKS audit).
- **Inspector** — vulnerability assessment of EC2, ECR images, Lambda.
- **Macie** — sensitive data discovery in S3.
- **IAM Access Analyzer** — over-privilege & external access detection.
- **Trusted Advisor** — basic best-practice checks.
- **Detective** — security investigation graphs.
- **CloudTrail** — control-plane audit log (Section 35).

#### Azure
- **Microsoft Defender for Cloud** — CSPM + CWPP + secure score.
- **Microsoft Sentinel** — cloud-native SIEM/SOAR.
- **Microsoft Entra ID Permissions Management** — CIEM.
- **Microsoft Purview** — data classification, DSPM elements.
- **Azure Policy** — guardrails as code.
- **Azure Activity Log + Monitor + Log Analytics**.

#### GCP
- **Security Command Center (SCC)** — central posture and threat detection.
- **Cloud Audit Logs** — admin/data access logs.
- **Chronicle Security Operations** — SIEM/SOAR.
- **Recommender** — IAM right-sizing suggestions.
- **Sensitive Data Protection (Cloud DLP)**.

### 4. Cloud Benchmarks & Frameworks

- **CIS Benchmarks** — per provider (CIS AWS Foundations Benchmark v3.0, CIS Azure, CIS GCP, CIS Kubernetes, CIS Docker).
- **CSA CCM (Cloud Controls Matrix)** v4 — 197 controls aligned with NIST/ISO/PCI.
- **CSA CAIQ** — questionnaire vendors complete; CSA STAR registry is the public listing.
- **NIST SP 800-53** + **800-210** (general access control for cloud).
- **FedRAMP** baselines for US Gov.
- **PCI DSS** in cloud — clarifications via PCI's *Cloud Computing Guidelines*.
- **ISO 27017 / 27018**.

### 5. Common Cloud Misconfigurations You Must Recognize

| Misconfiguration | Typical Service | Remediation |
|---|---|---|
| Public S3 / Blob / GCS bucket | Object storage | Block Public Access + bucket policy |
| Security Group `0.0.0.0/0` to SSH/RDP | EC2 / VM | Restrict to bastion or remove |
| IAM user with admin + access keys, no MFA | IAM | Replace with role + SSO + MFA |
| Unencrypted EBS / managed disk | Block storage | Default encryption + CMK |
| CloudTrail / Activity Log not multi-region | Logging | Enable org-wide trail |
| Public RDS / SQL DB | DBaaS | Private subnets + IAM auth |
| Stale unused IAM roles / users | IAM | Periodic Access Analyzer review |
| Wildcard `Action: "*"` in policy | IAM | Least-privilege |
| Long-lived access keys checked into Git | Secrets | Rotate, use OIDC, secret scan |
| Default VPC use without segmentation | Network | Custom VPCs and subnets |
| Public ECR / ACR images with secrets baked in | Container registries | Private registries, image scanning |
| Lambda functions with admin role | Serverless | Per-function least-priv role |
| `IMDSv1` enabled | EC2 metadata | Enforce IMDSv2 (hop-limit, token) |

### 6. The Cloud Kill Chain — How Attackers Move

A typical cloud breach:
1. **Credential exposure** — leaked key in GitHub, phished SaaS user.
2. **Reconnaissance** — call STS `GetCallerIdentity`, list buckets, list IAM.
3. **Privilege escalation** — abuse over-privileged role, `iam:PassRole`, lambda execution role.
4. **Persistence** — create new IAM user, access key, or backdoor role with trust to attacker account.
5. **Defense evasion** — disable CloudTrail, GuardDuty, or use unaudited region.
6. **Discovery** — list S3, RDS snapshots, secrets manager.
7. **Exfiltration** — copy snapshots cross-region, download S3 objects, share AMI publicly.

MITRE has a dedicated **ATT&CK for Cloud** matrix — memorize tactic names: Initial Access, Execution, Persistence, Privilege Escalation, Defense Evasion, Credential Access, Discovery, Lateral Movement, Collection, Exfiltration, Impact.

### 7. Identity Assessment (CIEM Focus)

- **Right-size IAM policies** — Access Analyzer "policy generation" creates least-priv based on actual usage.
- **Find unused permissions** (90-day inactive).
- **Detect cross-account trust to external accounts**.
- **Detect public role trust** (`Principal: "*"`).
- **Map identity blast radius** — graph of who-can-do-what.
- Tools: AWS Access Analyzer, Azure Permissions Mgmt, Wiz, Sonrai, Ermetic.

### 8. Workload Vulnerability Assessment (CWPP)

- **Agentless snapshot scanning** — Wiz/Orca clone disk snapshots; no agent install.
- **Agent-based** — CrowdStrike Falcon, Defender for Cloud agent, Sysdig Secure.
- **Container image scanning** — Trivy, Grype, Snyk, Aqua, Prisma. Scan in registry + at admission time.
- **Serverless scanning** — function code + dependencies + IAM role.
- **Runtime threat detection** — eBPF-based behavior monitoring (Falco, Sysdig).

### 9. Data Posture Assessment (DSPM)

- **Discover sensitive data** in storage, DBs, and SaaS (Macie, Purview, Cloud DLP).
- **Map data flow** (lineage).
- **Identify excessive access** (who has read on PII buckets that shouldn't?).
- **Tag and classify** automatically.
- **Continuously monitor** for new exposures.

### 10. Pen Testing in the Cloud

- Always check the provider's **acceptable use policy** — most allow customer-driven pen tests on customer-owned resources without prior approval (AWS, Azure, GCP); some services require notice.
- **Out-of-scope** for testers usually: provider-managed services like Lambda runtime internals, EKS control plane, S3 service itself.
- Use cloud-native tools: **Pacu** (AWS exploitation framework), **ScoutSuite** (multi-cloud audit), **Prowler** (AWS audit), **CloudSploit / CloudFox**, **Stratus Red Team**.

### 11. Continuous Compliance Automation

- **Policy-as-Code** — OPA/Rego, AWS Service Control Policies (SCPs), Azure Policy, GCP Org Policy.
- **IaC scanning** at PR-time — Checkov, tfsec, KICS, Terrascan, Snyk IaC.
- **Drift detection** — alert when deployed state diverges from code (AWS Config + Terraform plan in pipeline).
- **Auto-remediation** — Lambda / Function App reverts violations.
- **Compliance dashboards** — Security Hub, Defender for Cloud, SCC scoring.

### 12. Logging & Forensics in Cloud

Critical sources to pull during cloud IR:
- **Control plane audit** — CloudTrail, Activity Log, Cloud Audit Logs.
- **Network flow** — VPC Flow Logs, NSG Flow Logs, VPC Mirror, Packet Mirroring.
- **DNS** — Route 53 query logs, Azure DNS analytics, Cloud DNS query logs.
- **Identity** — Entra/AD sign-in, IAM events.
- **Storage access** — S3 server access logs, S3 Object Lambda access, Blob diagnostic logs.
- **Service-specific** — Lambda execution logs, ALB logs, API Gateway logs.
- **Container** — EKS audit logs, Kubernetes audit, kube-apiserver logs.

Best practice: **centralized, immutable, cross-account log archive** (e.g., dedicated AWS account with S3 Object Lock + KMS + access logging).

### 13. Cloud Incident Response Adaptations

- **Snapshot-first** — preserve EBS / disk snapshots for forensics before remediation.
- **Isolate** — change Security Group / NSG, detach instance profile, revoke session tokens via IAM.
- **Rotate credentials** quickly — short-lived STS tokens still active until expiration; set IAM policy `Deny` with date condition to immediately revoke.
- **Cross-region propagation** — attackers may have copied snapshots to another region; check.
- **Provider partnership** — vendor support can help with egregious cases (account takeover).
- Frameworks: **AWS IR Playbooks**, **Microsoft IR**, **NIST 800-61** still applies, **MITRE ATT&CK for Cloud**.

### 14. SaaS Posture (SSPM)

Don't forget Microsoft 365, Google Workspace, Salesforce, GitHub, Workday, Slack:
- **Check default sharing** (anonymous link, "anyone with the link").
- **Mailbox forwarding rules** (BEC indicator).
- **Third-party OAuth app consents** in Entra/Workspace.
- **MFA enforcement, conditional access**.
- **Audit log retention**.
- **Github org**: branch protection, signed commits, secret scanning, no public forks of internal repos.

---

## SOC L1 Analogy

A **Wiz** or **Defender for Cloud** alert lands in **Splunk**: *"EC2 instance i-0a1b2c3 has IMDSv1 enabled, public IP, security group 0.0.0.0/0:22, and IAM role with `s3:*` and `iam:PassRole`."*

1. **Translate the findings:** internet-exposed SSH + over-privileged role + IMDSv1 = catastrophic SSRF / metadata-theft chain just waiting to happen.
2. **Containment via automation:**
   - Enforce **IMDSv2** (`HttpTokens=required`).
   - Replace 0.0.0.0/0 with bastion CIDR.
   - Replace `s3:*` with explicit prefix list.
   - Remove `iam:PassRole` unless tightly scoped.
3. **Threat hunt:** any **CloudTrail** events from this instance role going to unfamiliar S3 buckets or AssumeRole calls?
4. **Map to MITRE ATT&CK Cloud:** T1552.005 (Cloud Instance Metadata API), T1078.004 (Valid Cloud Accounts).
5. **Long term:** add **AWS Config rule** denying IMDSv1, **SCP** at org level forbidding it, **CIEM tool** to detect future privilege creep, **CIS Benchmark** dashboard scoring.

That's the modern cloud assessment workflow — alert from a CSPM/CNAPP, validation in CloudTrail, fix via IaC, continuous compliance via policy-as-code.

---

## Mnemonics / Cheat Sheet

- **Cloud security alphabet:** **"CSPM-CWPP-CIEM-DSPM-CASB"** → "**Posture-Workload-Identity-Data-Saas**".
- **CNAPP = "All of the above in one platform"**.
- **AWS native quartet:** **Config-Inspector-GuardDuty-Macie** → "**CIGM = Configuration, Inspect, Guard, Macie**".
- **Azure equivalent:** **Defender for Cloud + Sentinel + Entra Permissions Mgmt + Purview**.
- **GCP equivalent:** **Security Command Center + Chronicle + Recommender + Cloud DLP**.
- **CIS Benchmarks** = "**most common compliance baseline**".
- **Most common cloud breach root cause:** **misconfiguration + exposed credentials**.
- **IMDS rule:** "**Always v2**".
- **Pen test tools:** **"Pacu / ScoutSuite / Prowler / Stratus"**.
- **Logging trio:** **"CloudTrail (control) + VPC Flow (network) + DNS (resolution)"**.
- **Cloud IR mantra:** "**Snapshot, isolate, rotate**".

---

## 5 Practice Questions

**Q1.** Which category of tool BEST detects an over-privileged IAM role that grants `s3:*` and `iam:PassRole` to a service account that hasn't used those permissions in 90 days?
A. CSPM
B. CIEM
C. CWPP
D. CASB

**Q2.** A SOC analyst is investigating a possible cloud incident. Which combination of native AWS data sources is MOST useful for reconstructing what an attacker did?
A. Trusted Advisor reports + S3 versioning
B. CloudTrail + VPC Flow Logs + Route 53 query logs
C. Billing reports + CloudFormation change sets
D. AMI publication history alone

**Q3.** A cloud architect wants to ensure that any future EC2 instance launched in the organization is REQUIRED to use IMDSv2. Which mechanism BEST enforces this preventively?
A. Manual quarterly audit
B. AWS Service Control Policy (SCP) at the AWS Organization level denying instances launched without `HttpTokens=required`
C. A weekly email reminder to administrators
D. AWS Trusted Advisor monthly report

**Q4.** Which framework is widely used to map cloud control objectives across NIST, ISO 27001, PCI, and others, and is published by the Cloud Security Alliance?
A. NIST SP 800-115
B. CSA Cloud Controls Matrix (CCM) and CAIQ
C. OWASP Top 10
D. ITIL v4

**Q5.** A vendor team is performing a penetration test on the company's AWS environment and wants to use a tool specifically designed for AWS exploitation, including privilege-escalation modules. Which tool BEST fits the requirement?
A. Nmap
B. Pacu
C. Wireshark
D. Hydra

---

### Answer Key & Detailed Explanations

**Q1 — B. CIEM.**
Cloud Infrastructure Entitlement Management is purpose-built for *identity and permission* analysis: unused privileges, over-permissive policies, blast-radius mapping. CSPM (A) focuses on resource configuration. CWPP (C) protects workloads at runtime. CASB (D) governs SaaS usage.

**Q2 — B. CloudTrail + VPC Flow Logs + Route 53 query logs.**
Together these cover control plane API actions, network connections, and DNS lookups — the backbone of cloud forensics. Trusted Advisor / S3 versioning (A) are not investigation primaries. Billing/CFN (C) are operational, not security focused. AMI history alone (D) covers only one resource type.

**Q3 — B. AWS Service Control Policy (SCP) at the AWS Organization level denying instances launched without `HttpTokens=required`.**
SCPs are *preventive* guardrails enforced by AWS regardless of role permissions. Manual audits (A) and email reminders (C) are reactive at best. Trusted Advisor (D) reports but doesn't prevent.

**Q4 — B. CSA Cloud Controls Matrix (CCM) and CAIQ.**
The CCM provides a cloud-specific control framework with mappings to NIST 800-53, ISO 27001, PCI DSS, HIPAA, and more. CAIQ is the questionnaire used by customers to evaluate vendors against the CCM (results published in CSA STAR). NIST 800-115 (A) is technical assessment guidance, not a cloud control framework. OWASP Top 10 (C) is web/app focused. ITIL (D) is service management.

**Q5 — B. Pacu.**
Pacu is an AWS-focused exploitation framework with modules for enumeration, privilege escalation, persistence, and exfiltration in AWS environments. Nmap (A) is general network scanning. Wireshark (C) is packet analysis. Hydra (D) is credential brute-forcing.

---

> **Section 37 takeaway for the exam:** Memorize the **CSPM / CWPP / CIEM / CNAPP / DSPM / CASB / SSPM** alphabet and what each *primarily* assesses. Lock in the **AWS native quartet (Config / Inspector / GuardDuty / Macie)** and Azure / GCP equivalents. Recognize **CIS Benchmarks + CSA CCM + FedRAMP** as the dominant cloud frameworks. For prevention questions, look for **policy-as-code (SCP / Azure Policy / OPA)**; for detection, look for **CSPM + native services**; for response, look for **snapshot, isolate, rotate**.
