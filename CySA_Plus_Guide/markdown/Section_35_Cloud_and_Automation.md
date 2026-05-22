# Section 35: Cloud and Automation

## Section Title & Core Concept

**Core Concept:** "The cloud" is **someone else's data center** — but with self-service APIs, on-demand scaling, and a different security model. CySA+ tests your understanding of **cloud service models (IaaS / PaaS / SaaS / FaaS)**, **deployment models (Public / Private / Hybrid / Community)**, **the Shared Responsibility Model**, and the *automation* that makes cloud usable at scale (IaC, CI/CD, autoscaling, serverless). Get the responsibility boundary wrong and you'll mis-prescribe controls — get it right and most exam questions fall into place.

---

## Detailed Breakdown

### 1. NIST 800-145 — The Five Essential Cloud Characteristics

The NIST definition is short but every word appears on exams.

1. **On-Demand Self-Service** — provision without human interaction.
2. **Broad Network Access** — over standard protocols (HTTPS).
3. **Resource Pooling** — multi-tenant, location-abstracted.
4. **Rapid Elasticity** — scale up/down quickly.
5. **Measured Service** — pay-per-use, metering.

### 2. Cloud Service Models (the most-tested topic)

| Model | What's provided | Example |
|---|---|---|
| **IaaS (Infrastructure as a Service)** | Virtual machines, storage, networks | AWS EC2 / EBS / VPC, Azure VM, GCP Compute Engine |
| **PaaS (Platform as a Service)** | Managed runtime, DB, app platform | AWS Elastic Beanstalk, Azure App Service, Heroku, RDS, Cloud SQL |
| **SaaS (Software as a Service)** | Full app delivered over web | Microsoft 365, Salesforce, Slack, ServiceNow |
| **FaaS / Serverless** | Function execution on demand | AWS Lambda, Azure Functions, Cloud Functions |
| **CaaS (Container as a Service)** | Container orchestration | EKS, AKS, GKE, ECS, Fargate, Cloud Run |
| **DBaaS** | Managed databases | RDS, Aurora, Azure SQL, DynamoDB, BigQuery |
| **DRaaS / BaaS / SECaaS** | Disaster Recovery / Backup / Security as a service | Veeam Cloud, Druva, CrowdStrike, Zscaler |
| **XaaS** | Anything-as-a-service umbrella | Generic |

**Mental model — "Pizza as a Service":** dough/sauce/cheese/oven analogy. With **on-prem** you make everything; with **IaaS** you bring toppings to a rented kitchen; **PaaS** is take-and-bake; **SaaS** is delivery.

### 3. Cloud Deployment Models

| Model | Who shares it | Notes |
|---|---|---|
| **Public** | Anyone — multitenant | AWS, Azure, GCP commercial regions |
| **Private** | One organization | On-prem private cloud (VMware Cloud Foundation, OpenStack), AWS GovCloud / dedicated regions |
| **Community** | Multiple orgs with shared concerns | Government, education, financial sector clouds |
| **Hybrid** | Mix of public + private | Bursting, regulated workloads on-prem, dev in public |
| **Multi-cloud** | Multiple public providers | Resilience, vendor-lock avoidance |

### 4. The Shared Responsibility Model — *the* exam favorite

You and the cloud provider split duties differently for each service model.

**General rule:** *The customer is always responsible for **data, identity, and configuration**.* The provider's share grows from IaaS → SaaS.

| Layer | On-prem | IaaS | PaaS | SaaS |
|---|---|---|---|---|
| Data | You | You | You | You |
| Identity / Access | You | You | You | You |
| Application / Code | You | You | You | Provider |
| Runtime | You | You | Provider | Provider |
| Operating System | You | You | Provider | Provider |
| Hypervisor / Virtualization | You | Provider | Provider | Provider |
| Physical Server | You | Provider | Provider | Provider |
| Network / Storage / Power | You | Provider | Provider | Provider |
| Physical Facility | You | Provider | Provider | Provider |

**Misread shared responsibility = misconfiguration.** S3 buckets exposed to the world (Capital One, Uber, US DoD) are *customer* failures, not Amazon's.

### 5. Cloud Reference Frameworks

- **NIST SP 800-144** — Guidelines on Security and Privacy in Public Cloud.
- **NIST SP 500-292** — Cloud Computing Reference Architecture.
- **CSA (Cloud Security Alliance)** — Cloud Controls Matrix (CCM), CAIQ questionnaire, STAR registry.
- **ISO/IEC 27017 / 27018** — Cloud-specific controls + PII in cloud.
- **FedRAMP** — US Federal cloud authorization (Low / Moderate / High / LiSaaS).
- **CSA Egregious 11 / Pandemic 11** — top cloud threats list.

### 6. Cloud Identity & Access

- **IAM** in cloud is the new perimeter — everything authenticates via API keys, IAM users, IAM roles, service accounts.
- **Roles vs Users** — prefer roles assumed via STS / managed identity over long-lived keys.
- **OIDC federation** for CI/CD (GitHub Actions → AWS via OIDC, no static keys).
- **SSO + SCIM** for workforce identity into SaaS.
- **Conditional Access / Risk-based** policies for SaaS sign-ins.
- **Privileged Identity Management (PIM)** for time-bound elevation.
- **Cross-account roles** with `ExternalId` to prevent confused-deputy attacks.

### 7. Cloud Networking Essentials

- **VPC / VNet** — isolated virtual network.
- **Subnets** — public (route to IGW) vs private (NAT GW or VPC endpoint to outside).
- **Route tables, NACLs (stateless), Security Groups (stateful)**.
- **Transit Gateway / Hub-and-spoke** for multi-VPC.
- **VPC endpoints / PrivateLink** keep traffic on the backbone.
- **Direct Connect / ExpressRoute / Cloud Interconnect** — dedicated link from on-prem.
- **DDoS protection** — AWS Shield, Azure DDoS Protection, Cloud Armor.
- **CDN / WAF** — CloudFront/Cloudflare/Front Door + AWS WAF, Azure WAF, Cloud Armor.

### 8. Cloud Storage Patterns

- **Object** (S3, Blob, GCS) — buckets, versioning, lifecycle policies, default encryption (SSE-S3 / SSE-KMS / SSE-C / CSE).
- **Block** (EBS, Managed Disks, Persistent Disk) — for VM volumes.
- **File** (EFS, Azure Files, Filestore) — NFS/SMB.
- **Archive** (Glacier, Archive tier) — long-term, retrieval delays.
- **Encryption defaults** vary; verify at-rest + in-transit.
- **Public access** must be blocked unless intentional (S3 Block Public Access account-level guardrail).

### 9. Automation & Orchestration in Cloud

- **Infrastructure as Code (IaC):** Terraform, Pulumi, AWS CloudFormation, Azure Bicep / ARM, Google Deployment Manager.
- **Configuration management:** Ansible, Puppet, Chef, Salt.
- **CI/CD:** GitHub Actions, GitLab CI, Jenkins, Azure DevOps, AWS CodePipeline, CircleCI.
- **Container orchestration:** Kubernetes (EKS/AKS/GKE), Docker Swarm, Nomad.
- **Serverless deployment:** AWS SAM, Serverless Framework, Azure Functions Core Tools.
- **Policy as Code:** OPA / Rego, AWS SCPs, Azure Policy, GCP Org Policy.
- **Drift detection:** Compares deployed state vs desired state (Terraform plan, AWS Config rules).

#### Why automation = security
- **Repeatable, reviewed builds** (peer review on PRs).
- **Eliminate snowflake servers**.
- **Compliance scanning at build time** (Checkov, tfsec, KICS, Trivy IaC).
- **Auto-remediation** (Lambda triggered on Config rule violations).
- **Faster recovery** (re-deploy from code, not manual rebuilds).

### 10. Cloud-Specific Threats (CSA Pandemic 11 highlights)

1. Insufficient identity / credential management.
2. Insecure interfaces & APIs.
3. **Misconfiguration** & inadequate change control (≈ #1 real-world cause).
4. Lack of cloud security architecture & strategy.
5. Insecure software development.
6. Unsecured third-party resources / supply chain.
7. System vulnerabilities.
8. Accidental cloud data disclosure.
9. Misconfigured serverless / container workloads.
10. Organized crime / hackers / APTs.
11. Cloud storage data exfiltration.

### 11. Cloud Logging & Monitoring (Section 37 dives deeper)

- AWS: **CloudTrail** (API audit), **CloudWatch** (metrics/logs), **GuardDuty** (threat detection), **Security Hub** (aggregation), **Config** (resource state), **Macie** (data classification).
- Azure: **Activity Log**, **Defender for Cloud**, **Sentinel** (SIEM), **Monitor**, **Purview**.
- GCP: **Cloud Audit Logs**, **Security Command Center**, **Chronicle**, **Cloud Logging**.
- Centralize to SIEM (Splunk, Sentinel, Chronicle, Elastic).
- Enable **CloudTrail multi-region + organization trail + log file validation + S3 bucket immutability**.

### 12. Encryption in Cloud

- **KMS** services manage envelope encryption (Section 31).
- **Customer-Managed Keys (CMK)** vs provider-managed.
- **BYOK (Bring Your Own Key) / HYOK (Hold Your Own Key)** for high-assurance scenarios.
- **Confidential Computing** (TEE-based) for in-use encryption — AWS Nitro Enclaves, Azure Confidential VMs, GCP Confidential VMs.

### 13. Region, Zone, Edge Concepts

- **Region** — geographic area (AWS us-east-1).
- **Availability Zone (AZ)** — separate datacenter within a region.
- **Edge / PoP** — CDN locations close to users.
- High availability = multi-AZ; disaster recovery = multi-region.

### 14. Migration Strategies — The "6 Rs"
1. **Rehost** (lift-and-shift).
2. **Replatform** (lift-and-tinker).
3. **Repurchase** (move to SaaS).
4. **Refactor / Re-architect** (cloud-native rewrite).
5. **Retire** (decommission).
6. **Retain** (keep on-prem for now).

### 15. The "Why Cloud" Pillars (Well-Architected)

AWS Well-Architected (and similar Azure/GCP frameworks) define five (now six) pillars:
1. **Operational Excellence**.
2. **Security**.
3. **Reliability**.
4. **Performance Efficiency**.
5. **Cost Optimization**.
6. **Sustainability** (added 2021).

Security pillar tenets: identity foundation, traceability, defense-in-depth, automation, encryption, prepare for events.

---

## SOC L1 Analogy

A new alert in **AWS Security Hub** (relayed into **Splunk**): *"S3 bucket `acme-prod-backups` has Block Public Access disabled and a recent ACL changed to `AllUsers READ`."*

1. You consult the **Shared Responsibility Model** — bucket configuration is *customer* responsibility.
2. **CloudTrail** shows the change came from `arn:aws:iam::1234:user/dev-jdoe` at 02:14 UTC. Was that intended? Cross-check the change ticket — none.
3. You list bucket contents (`s3 ls`) — historical DB snapshots with PII. Section 30 kicks in: classification = Confidential PII.
4. **Containment** via automation: CloudWatch Event triggers a Lambda that re-enables Block Public Access and reverts the ACL — auto-remediation.
5. **Identity check**: rotate `dev-jdoe`'s keys, force MFA, review IAM policy for least privilege; possibly revoke `s3:PutBucketAcl`.
6. **Investigation**: GuardDuty findings? Macie classification on the bucket? Any external GET requests in CloudFront/server logs while it was open?
7. **Process**: open IR ticket; if any data was actually accessed, GDPR's 72-hour clock from Section 30 starts.
8. Long-term: enforce **SCP** at the AWS Organization level that *prevents* disabling Block Public Access; add **Config rule** for continuous compliance; automate via IaC so manual ACL changes are caught at PR time.

This is the modern SOC's day job — cloud + automation + IAM + data classification all in one alert.

---

## Mnemonics / Cheat Sheet

- **5 NIST Essentials:** **"On-Demand, Broad, Pooled, Elastic, Measured"** → "**ODBPEM**" (just memorize the words).
- **Service Models stack (low → high):** **IaaS → PaaS → SaaS → FaaS** → "**I-P-S-F**".
- **Pizza analogy:** "**Bake / Take-and-Bake / Delivery / Function-Pizza**."
- **Shared Responsibility rule of thumb:** "**Data + Identity + Config = always you**."
- **Deployment models:** **"Public / Private / Hybrid / Community / Multi-cloud"**.
- **AWS audit/log trio:** **CloudTrail (API) + CloudWatch (metrics/logs) + Config (state)**. "**Trail-Watch-Config = TWC**".
- **6 Rs of migration:** **"Rehost-Replatform-Repurchase-Refactor-Retire-Retain"** → "**R-R-R-R-R-R**".
- **Region vs AZ:** "**R = geography; AZ = building**".
- **Pandemic 11 #1 = misconfiguration**.
- **WA pillars:** "**OS-RP-CS**" → Ops, Sec, Reliability, Perf, Cost, Sustainability.

---

## 5 Practice Questions

**Q1.** A company runs its application on AWS Elastic Beanstalk, which manages the OS, runtime, and patching automatically; the company writes only the application code. Which service model BEST describes this deployment?
A. IaaS
B. PaaS
C. SaaS
D. On-premises

**Q2.** A small business is concerned that uploading customer files to AWS S3 might expose them publicly. Under the Shared Responsibility Model, which party is PRIMARILY responsible for ensuring the bucket access policy and Block Public Access setting are correct?
A. The customer
B. AWS
C. The end user
D. The auditor

**Q3.** A SOC team wants to ensure that any change to AWS resource configuration (such as opening a security group port to 0.0.0.0/0) is detected and automatically remediated. Which combination of services BEST achieves this?
A. AWS CloudTrail logs alone
B. AWS Config rules + EventBridge + Lambda for automated remediation
C. Amazon S3 versioning
D. AWS Trusted Advisor reports emailed monthly

**Q4.** Which deployment model is BEST suited for a U.S. defense contractor required to keep certain workloads in a cloud environment shared only with other defense organizations?
A. Public cloud
B. Private cloud only
C. Community cloud
D. Hybrid cloud burst to public

**Q5.** A cloud architect is implementing identity for a CI/CD pipeline that needs to deploy to AWS. To AVOID storing long-lived AWS access keys in the CI tool, which approach is BEST?
A. Generate an IAM user with an access key and store it in CI secrets
B. Use OIDC federation between the CI provider and AWS, assuming an IAM Role with short-lived STS credentials
C. Email the production root credentials to the build server
D. Hardcode keys into the pipeline configuration file

---

### Answer Key & Detailed Explanations

**Q1 — B. PaaS.**
Elastic Beanstalk gives the customer a managed platform where they bring code only; OS, runtime, and patching are provider-managed. IaaS (A) would require the customer to manage VMs themselves. SaaS (C) is a fully delivered application like Salesforce. On-prem (D) is owned hardware.

**Q2 — A. The customer.**
Bucket configuration — including ACLs and Block Public Access — falls under "data and configuration," which the customer always owns under the Shared Responsibility Model. AWS (B) is responsible for the underlying S3 service durability and security. The end user (C) and auditor (D) are not responsible parties for the configuration choice.

**Q3 — B. AWS Config rules + EventBridge + Lambda for automated remediation.**
Config evaluates resource compliance; EventBridge routes events; Lambda performs the remediation action. CloudTrail alone (A) is just an API audit log. S3 versioning (C) is for object-level recovery. Trusted Advisor monthly emails (D) are slow and not automated.

**Q4 — C. Community cloud.**
A community cloud is shared by organizations with common requirements (e.g., DoD ImpactLevel-5 environments — AWS GovCloud, Azure Government). Public (A) doesn't meet the contractor's isolation needs by itself. Private (B) is single-tenant only. Hybrid (D) doesn't define the regulated tier alone.

**Q5 — B. Use OIDC federation between the CI provider and AWS, assuming an IAM Role with short-lived STS credentials.**
OIDC federation eliminates static long-lived keys. The CI provider presents an OIDC token that AWS trusts (via an Identity Provider) and grants a temporary STS credential scoped to the role. Storing or hardcoding access keys (A, C, D) is poor hygiene and frequently the root cause of cloud breaches.

---

> **Section 35 takeaway for the exam:** Memorize **IaaS / PaaS / SaaS / FaaS** with one example each; lock in the **Shared Responsibility** rule ("data, identity, config = customer always"); know the **5 NIST essentials**, the **6 Rs of migration**, and the **AWS audit trio (CloudTrail / CloudWatch / Config)**. When in doubt about a misconfiguration question, the answer almost always involves the *customer's* configuration, plus an **automation/policy guardrail** to prevent recurrence.
