# Section 35: Cloud and Automation

---

## Core Concept

Cloud computing fundamentally changes how organizations deploy, manage, and secure infrastructure. Automation enables consistent, repeatable security operations at scale. Together, they represent the modern security landscape that CySA+ analysts must understand.

---

## Detailed Breakdown

### 1. Cloud Service Models

| Model | You Manage | Provider Manages | Example |
|-------|-----------|-----------------|---------|
| **IaaS** (Infrastructure as a Service) | OS, apps, data, middleware | Hardware, hypervisor, networking, storage | AWS EC2, Azure VMs, GCP Compute |
| **PaaS** (Platform as a Service) | Apps, data | OS, middleware, runtime, hardware | Heroku, AWS Elastic Beanstalk, Azure App Service |
| **SaaS** (Software as a Service) | Just use it (data/config only) | Everything else | Microsoft 365, Salesforce, Gmail |

**Mnemonic:** **"Pizza as a Service"**
- IaaS = You get oven, dough, toppings (build your own pizza)
- PaaS = You get dough and oven (add your toppings)
- SaaS = Pizza delivered (just eat it)

---

### 2. Cloud Deployment Models

| Model | Description | Use Case |
|-------|-------------|----------|
| **Public Cloud** | Shared infrastructure, multi-tenant | Cost-effective, scalable (AWS, Azure, GCP) |
| **Private Cloud** | Dedicated to one organization | High security/compliance needs |
| **Hybrid Cloud** | Mix of public and private | Sensitive data on-prem, scaling in cloud |
| **Community Cloud** | Shared by organizations with common needs | Government, healthcare consortiums |

---

### 3. Shared Responsibility Model

**The most important cloud security concept:**

```
┌─────────────────────────────────────────────────┐
│            CUSTOMER RESPONSIBILITY               │
│  (Security IN the cloud)                        │
│  - Data classification & encryption             │
│  - Identity & access management                 │
│  - Application security                         │
│  - OS patching (IaaS)                          │
│  - Network & firewall configuration            │
│  - Client-side encryption                       │
├─────────────────────────────────────────────────┤
│            PROVIDER RESPONSIBILITY               │
│  (Security OF the cloud)                        │
│  - Physical data center security               │
│  - Hardware maintenance                         │
│  - Hypervisor security                         │
│  - Network infrastructure                       │
│  - Storage infrastructure                       │
└─────────────────────────────────────────────────┘
```

**Key Rule:** The more "as-a-Service" you use, the MORE the provider manages (and the LESS you manage). But you ALWAYS own your data security and identity management.

---

### 4. Cloud Security Threats

| Threat | Description |
|--------|-------------|
| **Misconfiguration** | #1 cloud vulnerability — open S3 buckets, permissive security groups |
| **Insecure APIs** | Poorly secured cloud APIs allow unauthorized access |
| **Account hijacking** | Compromised cloud credentials |
| **Insider threats** | Cloud provider employees with access |
| **Data breaches** | Multi-tenant data leakage |
| **Insufficient IAM** | Over-permissive roles and policies |
| **Shadow IT** | Departments using unapproved cloud services |
| **Data residency** | Data stored in unexpected geographic locations |

---

### 5. Cloud Security Tools and Concepts

| Tool/Concept | Purpose |
|-------------|---------|
| **CASB (Cloud Access Security Broker)** | Visibility and control over cloud service usage |
| **CSPM (Cloud Security Posture Management)** | Detects misconfigurations in cloud environments |
| **CWPP (Cloud Workload Protection Platform)** | Protects workloads (VMs, containers, serverless) |
| **CNAPP (Cloud-Native Application Protection)** | Combines CSPM + CWPP + more |
| **Cloud WAF** | Protects web applications in the cloud |
| **VPC (Virtual Private Cloud)** | Isolated network within public cloud |
| **Security Groups** | Cloud-native firewall rules (stateful) |
| **NACLs** | Network Access Control Lists (stateless, VPC-level) |

**CASB Functions (mnemonic: "VCDT"):**
- **V**isibility — What cloud services are being used?
- **C**ompliance — Are cloud uses meeting policies?
- **D**ata Security — DLP, encryption in cloud
- **T**hreat Protection — Detect anomalies in cloud activity

---

### 6. Identity in the Cloud

| Concept | Description |
|---------|-------------|
| **IAM Policies** | JSON documents defining permissions |
| **Roles** | Temporary permission sets (preferred over long-term credentials) |
| **Federation** | Use on-prem identity (AD) to access cloud resources |
| **Service Accounts** | Non-human accounts for applications |
| **MFA** | Required for all cloud console/admin access |
| **Least Privilege** | Start with zero permissions, add only what's needed |
| **Conditions** | Restrict access by time, IP, MFA status |

**Critical Rule:** Never use root/owner accounts for daily operations. Use IAM users/roles with least privilege.

---

### 7. Cloud Logging and Monitoring

| AWS | Azure | GCP | Purpose |
|-----|-------|-----|---------|
| **CloudTrail** | Activity Log | Cloud Audit Logs | API activity logging (who did what) |
| **CloudWatch** | Azure Monitor | Cloud Monitoring | Performance and operational metrics |
| **GuardDuty** | Sentinel | Security Command Center | Threat detection |
| **Config** | Azure Policy | Asset Inventory | Configuration compliance |
| **VPC Flow Logs** | NSG Flow Logs | VPC Flow Logs | Network traffic metadata |

---

### 8. Infrastructure as Code (IaC)

**What:** Defining infrastructure in code files instead of manual configuration.

**Tools:**

| Tool | Type | Language |
|------|------|----------|
| **Terraform** | Multi-cloud IaC | HCL (HashiCorp Configuration Language) |
| **AWS CloudFormation** | AWS-specific IaC | JSON/YAML |
| **Azure ARM/Bicep** | Azure-specific IaC | JSON/Bicep |
| **Ansible** | Configuration management | YAML |
| **Puppet/Chef** | Configuration management | Ruby-based |

**Security Benefits of IaC:**
- Consistent, repeatable deployments (no configuration drift)
- Version controlled (audit trail of changes)
- Code review for infrastructure changes
- Automated security scanning of templates
- Immutable infrastructure (replace, don't patch)

**IaC Security Scanning Tools:** Checkov, tfsec, KICS, Terrascan

---

### 9. Container Security

**Containers (Docker/Kubernetes) introduce new attack surfaces:**

| Risk | Mitigation |
|------|-----------|
| Vulnerable base images | Scan images (Trivy, Snyk), use minimal base images |
| Running as root | Non-root containers, read-only filesystem |
| Secrets in images | Use secret management (Vault, K8s secrets) |
| Container escape | Keep host kernel patched, use gVisor/Kata |
| Unrestricted networking | Network policies, service mesh |
| Outdated images | Automated rebuild with latest patches |

---

### 10. Serverless Security

**Serverless (AWS Lambda, Azure Functions):** No servers to manage, but new security considerations:

| Concern | Description |
|---------|-------------|
| **Function permissions** | Each function needs least-privilege IAM role |
| **Event injection** | Malicious data in event triggers |
| **Dependency vulnerabilities** | Third-party packages in function code |
| **Cold start timing** | Not security-critical but affects performance |
| **Logging** | Ensure functions log security events |
| **Secrets management** | Don't hardcode secrets in function code |

---

## SOC L1 Analogy

**Alert: "AWS GuardDuty: UnauthorizedAccess — API call from unusual IP"**

1. Check CloudTrail: What API call was made? (e.g., `DescribeInstances`, `GetSecretValue`)
2. Who made it? (IAM user/role)
3. From where? (Unusual geographic location or IP)
4. Was it successful? (Check response codes)
5. What else did this identity do? (Correlate all API calls from same identity)
6. Is the access key compromised? → Disable immediately, investigate

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| Service models | "IaaS=Infrastructure, PaaS=Platform, SaaS=Software" = "I Provide Software" |
| Shared responsibility | "IN the cloud = yours, OF the cloud = theirs" |
| Cloud #1 threat | "Misconfiguration is the new vulnerability" |
| CASB functions | "VCDT" = Visibility, Compliance, Data security, Threat protection |
| IaC benefit | "Code = Consistent, Auditable, Repeatable" |
| Container security | "Scan before deploy, run non-root, patch the host" |
| Cloud IAM rule | "Never use root, always least privilege, always MFA" |
| CloudTrail | "CloudTrail = Who did what in AWS" |

---

## 5 Practice Questions

### Question 1
A security analyst discovers an S3 bucket with public read access containing customer PII. Under the shared responsibility model, who is responsible for this misconfiguration?

A) AWS (cloud provider)  
B) The customer organization  
C) Both equally  
D) The internet service provider

### Question 2
An organization wants visibility into all cloud services employees are using (including unauthorized/shadow IT) and the ability to enforce data loss prevention policies. Which tool is MOST appropriate?

A) CSPM  
B) CASB  
C) WAF  
D) SIEM

### Question 3
A DevOps team uses Terraform to manage infrastructure. A security scan of the Terraform files reveals a security group allowing inbound SSH (port 22) from 0.0.0.0/0. When is the BEST time to catch this?

A) After deployment during a penetration test  
B) During the code review / CI pipeline before deployment  
C) During the annual compliance audit  
D) After a breach occurs

### Question 4
Which cloud security tool continuously monitors cloud resource configurations and alerts on deviations from security best practices (like open security groups or unencrypted storage)?

A) CASB  
B) CSPM (Cloud Security Posture Management)  
C) EDR  
D) SIEM

### Question 5
A container image scan reveals a critical CVE in the base image (Ubuntu 20.04 with unpatched OpenSSL). What is the BEST remediation?

A) Deploy the container and patch OpenSSL after deployment  
B) Rebuild the image with an updated base image that includes the patched OpenSSL, then redeploy  
C) Ignore the finding since containers are ephemeral  
D) Add a WAF in front of the container

---

## Answer Key

**Q1: B)** Shared responsibility: AWS secures the infrastructure; the customer configures access controls. S3 bucket permissions are the customer's responsibility.

**Q2: B)** CASB provides visibility into cloud usage (including shadow IT) and enforces security policies including DLP.

**Q3: B)** "Shift left" — catch misconfigurations in IaC templates during code review/CI before they reach production.

**Q4: B)** CSPM continuously monitors cloud configurations against security benchmarks and best practices.

**Q5: B)** Immutable infrastructure principle — rebuild with patched base image rather than patching running containers.
