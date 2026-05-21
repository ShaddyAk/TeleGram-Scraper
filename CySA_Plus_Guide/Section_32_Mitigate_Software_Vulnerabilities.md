# Section 32: Mitigate Software Vulnerabilities and Attacks

---

## Core Concept

Software vulnerabilities are flaws in code that attackers exploit to gain unauthorized access, execute malicious code, or disrupt services. This section covers common software attacks (buffer overflows, race conditions, injection attacks) and the technical mitigations that prevent them.

**ELI5:** Software is like a house built from code. Vulnerabilities are construction defects — cracks in the foundation, unlocked windows, or weak walls. Mitigation is finding and reinforcing those weak points.

---

## Detailed Breakdown

### 1. Buffer Overflow Attacks

**What is it?** When a program writes more data to a memory buffer than it was designed to hold, overwriting adjacent memory and potentially executing attacker code.

**ELI5:** Imagine a glass that holds 8oz of water. You pour 16oz — the extra overflows onto the table (adjacent memory), potentially short-circuiting something important.

**Types:**
- **Stack-based overflow** — Overwrites return addresses on the stack (most common)
- **Heap-based overflow** — Corrupts dynamically allocated memory
- **Integer overflow** — Arithmetic exceeds maximum value, causing unexpected behavior

**Mitigations:**

| Mitigation | How It Helps |
|-----------|-------------|
| **DEP (Data Execution Prevention)** | Marks memory regions as non-executable |
| **ASLR (Address Space Layout Randomization)** | Randomizes memory addresses |
| **Stack Canaries** | Sentinel values detect overflow before return |
| **Bounds Checking** | Validate input length before copying |
| **Safe functions** | Use strncpy() instead of strcpy(), snprintf() instead of sprintf() |
| **Compiler protections** | /GS flag (MSVC), -fstack-protector (GCC) |

---

### 2. Race Conditions

**What is it?** When the outcome depends on the timing of uncontrolled events — two processes accessing the same resource simultaneously with unexpected results.

**Types:**
- **TOCTOU (Time of Check to Time of Use)** — Security check happens, then state changes before action
- **Example:** File permissions checked (OK), then file is swapped with a malicious one before it's opened

**Mitigations:**
- Proper locking mechanisms (mutexes, semaphores)
- Atomic operations
- Minimize time between check and use
- File locking during operations

---

### 3. Improper Input Handling

**The root cause of MOST software vulnerabilities.**

| Vulnerability | Cause | Example |
|--------------|-------|---------|
| **SQL Injection** | Unsanitized input in SQL queries | `' OR 1=1 --` in login field |
| **Command Injection** | Unsanitized input passed to OS commands | `; rm -rf /` appended to filename |
| **LDAP Injection** | Unsanitized input in LDAP queries | Modified LDAP filter to bypass auth |
| **XML Injection** | Unsanitized XML input | XXE (XML External Entity) attacks |
| **XSS** | Unsanitized output in HTML | `<script>alert('xss')</script>` |

**Universal Mitigations:**
- **Input validation** (whitelist acceptable characters)
- **Output encoding** (escape special characters)
- **Parameterized queries** (never concatenate user input into queries)
- **Least privilege** (application runs with minimal permissions)
- **WAF** (blocks known attack patterns)

---

### 4. Injection Attacks Deep Dive

#### SQL Injection:
```
Normal:  SELECT * FROM users WHERE name='bob' AND pass='secret'
Attack:  SELECT * FROM users WHERE name='' OR 1=1--' AND pass='anything'
```
The `' OR 1=1--` makes the WHERE clause always true — returns all users.

**Prevention:**
- Parameterized queries / prepared statements (PRIMARY defense)
- Stored procedures
- Input validation
- Least privilege DB accounts
- WAF rules

#### Command Injection:
```
Normal:  ping 192.168.1.1
Attack:  ping 192.168.1.1; cat /etc/passwd
```
The `;` terminates the first command and executes another.

**Prevention:**
- Never pass user input to system commands
- Input validation (whitelist allowed characters)
- Use APIs instead of shell commands
- Run with least privilege

---

### 5. Memory Corruption Vulnerabilities

| Type | Description | Impact |
|------|-------------|--------|
| **Use-After-Free** | Accessing memory after it's been freed | Code execution |
| **Double-Free** | Freeing same memory twice | Heap corruption |
| **Null Pointer Dereference** | Accessing memory at address zero | Crash (DoS) |
| **Dangling Pointer** | Pointer to freed memory | Unpredictable behavior |
| **Format String Attack** | User input as format string (`%x%x%x`) | Memory disclosure, code execution |

**Mitigations:**
- Memory-safe languages (Rust, Go, Java instead of C/C++)
- Static analysis tools
- Fuzzing (automated random input testing)
- AddressSanitizer (ASan) during development

---

### 6. Privilege Escalation

**Vertical:** Going from low-privilege user to admin/root
**Horizontal:** Accessing another user's resources at the same privilege level

| Method | Description |
|--------|-------------|
| **Kernel exploits** | Exploit OS kernel vulnerability |
| **SUID/SGID abuse** | Misconfigurated binaries running as root |
| **DLL hijacking** | Place malicious DLL in search path |
| **Unquoted service paths** | Windows service with spaces in path |
| **Credential harvesting** | Stealing cached/stored credentials |
| **Token manipulation** | Impersonating other users' tokens |

**Mitigations:**
- Patch OS and kernel regularly
- Remove unnecessary SUID binaries
- Least privilege for all accounts
- Application whitelisting
- Monitor for privilege changes

---

### 7. Insecure Code Practices

| Bad Practice | Risk | Fix |
|-------------|------|-----|
| **Hardcoded credentials** | Anyone reading code has access | Use environment variables/vaults |
| **Missing error handling** | Stack traces reveal internals | Generic error messages to users |
| **Insecure deserialization** | RCE through crafted objects | Validate and sanitize serialized data |
| **Insecure randomness** | Predictable tokens/keys | Use cryptographic PRNGs (CSPRNG) |
| **Debug mode in production** | Verbose errors, extra endpoints | Disable all debug features |
| **Missing integrity checks** | Tamperable updates/files | Code signing, hash verification |

---

### 8. Software Development Security

#### Secure SDLC (Software Development Lifecycle):

| Phase | Security Activity |
|-------|-------------------|
| **Requirements** | Define security requirements, threat modeling |
| **Design** | Security architecture review, design patterns |
| **Development** | Secure coding standards, code review |
| **Testing** | SAST, DAST, penetration testing, fuzzing |
| **Deployment** | Hardening, configuration review |
| **Maintenance** | Patch management, vulnerability monitoring |

#### Testing Types:

| Test Type | What It Does | When |
|-----------|-------------|------|
| **SAST (Static)** | Analyzes source code without executing | During development |
| **DAST (Dynamic)** | Tests running application from outside | After deployment |
| **IAST (Interactive)** | Combines SAST+DAST with instrumentation | During testing |
| **SCA (Software Composition Analysis)** | Checks third-party libraries for known vulns | During build |
| **Fuzzing** | Sends random/malformed input to find crashes | During testing |

---

### 9. Reverse Engineering Protections

| Protection | Purpose |
|-----------|---------|
| **Code obfuscation** | Makes decompiled code hard to understand |
| **Anti-debugging** | Detects and prevents debugger attachment |
| **Packing** | Compresses/encrypts executable |
| **Integrity checking** | Detects code modification |
| **License checks** | Validates authorized usage |

---

## SOC L1 Analogy

**Scenario:** IDS alert — "SQL Injection attempt detected on login page."

1. Review the alert in Splunk — see the malicious payload in the URI/POST body
2. Identify source IP and determine if attack was successful
3. Check web server logs: Did it return 200 OK with data? Or 403/500 (blocked/error)?
4. If successful — immediate incident response (data breach possible)
5. Map to MITRE ATT&CK: Initial Access -> Exploit Public-Facing Application (T1190)
6. Short-term: WAF rule to block pattern; Long-term: fix the code (parameterized queries)

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| Buffer overflow protections | "DASC" = DEP, ASLR, Stack Canaries, Compiler protections |
| Injection prevention | "PIV-LW" = Parameterized queries, Input validation, Validate output, Least privilege, WAF |
| SQL injection indicator | "Single quote + OR + comment = SQLi" |
| TOCTOU | "Check...swap...use = race condition" |
| Memory-safe languages | "Rust, Go, Java = Safe; C, C++ = Dangerous" |
| Testing types | "SAST=Source, DAST=Deployed, IAST=Instrumented, SCA=Supply chain" |
| Privilege escalation types | "Vertical=Up (user to admin), Horizontal=Sideways (user to user)" |
| Secure SDLC | "Every phase needs security — not just at the end" |

---

## 5 Practice Questions

### Question 1
A web application constructs SQL queries by directly concatenating user input. An attacker submits `' OR '1'='1` in the username field. Which vulnerability is being exploited?

A) Cross-Site Scripting (XSS)  
B) SQL Injection  
C) Buffer Overflow  
D) Cross-Site Request Forgery

### Question 2
Which memory protection technique randomizes the addresses where system libraries and executables are loaded, making exploitation unreliable?

A) Data Execution Prevention (DEP)  
B) Stack Canaries  
C) Address Space Layout Randomization (ASLR)  
D) Code Signing

### Question 3
A developer uses `strcpy()` to copy user-supplied input into a 64-byte buffer without checking input length. What vulnerability does this introduce?

A) Race condition  
B) SQL injection  
C) Buffer overflow  
D) Insecure deserialization

### Question 4
A security tool analyzes application source code for vulnerabilities without executing the program. Which type of testing is this?

A) DAST (Dynamic Application Security Testing)  
B) SAST (Static Application Security Testing)  
C) Fuzzing  
D) Penetration Testing

### Question 5
An attacker exploits a TOCTOU vulnerability. Which of the following BEST describes this attack?

A) Overflowing a memory buffer to execute arbitrary code  
B) Injecting SQL commands into a database query  
C) Exploiting the time gap between a security check and the action, altering the resource between these events  
D) Sending excessive traffic to crash a service

---

## Answer Key

**Q1: B)** SQL injection — user input directly concatenated into SQL query, `' OR '1'='1` modifies query logic.

**Q2: C)** ASLR randomizes memory addresses — attacker can't predict where to jump code execution.

**Q3: C)** Buffer overflow — `strcpy()` with no bounds checking allows writing beyond the 64-byte buffer.

**Q4: B)** SAST analyzes source/compiled code statically (without running) to find vulnerabilities.

**Q5: C)** TOCTOU = Time of Check to Time of Use — the resource changes between the security check and the actual use.
