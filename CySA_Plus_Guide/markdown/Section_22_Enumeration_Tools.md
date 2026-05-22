# Section 22: Enumeration Tools

## Section Title & Core Concept

**Core Concept:** *Enumeration* is the **systematic act of asking a target "who are you and what services do you run?"** It sits between *passive reconnaissance* (just looking around) and *active exploitation* (actually attacking). Tools like **Nmap, hping3, Responder, Recon-ng, theHarvester, and Angry IP Scanner** generate the raw data — IP ranges, open ports, OS fingerprints, software versions, usernames — that fuels both red-team attacks and blue-team defense. As a SOC L1, you must know what these tools *look like on the wire* so you can recognize them when an attacker uses them against you.

---

## Detailed Breakdown

### 1. Reconnaissance vs. Enumeration vs. Scanning

Imagine you're casing a bank. **Passive reconnaissance** is sitting across the street with binoculars (you collect public info — Google, LinkedIn, Shodan, WHOIS). **Scanning** is walking up to every door and tugging the handle to see if it's unlocked (you send packets to discover live hosts and open ports). **Enumeration** is the next, deeper step — once you find an open door, you stick your head in and ask, *"Hi! What's your name, what version are you, and who are your users?"*

| Phase | Activity | Detection Risk |
|---|---|---|
| Passive Recon | OSINT — Google dorks, social media, DNS records, Shodan | Almost zero |
| Active Scanning | Ping sweeps, port scans | Medium (logs/IDS) |
| Enumeration | Banner grabbing, SMB null sessions, SNMP walking, LDAP queries | High |

**SOC L1 rule of thumb:** Passive recon rarely shows up in your Splunk console. Active scanning *always* does, and enumeration is loud — multiple connections per host, unusual protocols.

### 2. The Big Tools — What they do, what they look like

#### A. Nmap (Network Mapper) — *the king*
Open-source port scanner & service discovery tool by Gordon "Fyodor" Lyon.

**Scan types you MUST memorize:**
| Flag | Name | What happens |
|---|---|---|
| `-sS` | SYN / "Half-open" / "Stealth" scan | Sends SYN; if SYN-ACK received → open; never completes 3-way handshake. Default for root. |
| `-sT` | TCP Connect | Full 3-way handshake. Loud, logged. Default for non-root. |
| `-sU` | UDP scan | Slow, unreliable. Critical for finding DNS, SNMP, NTP. |
| `-sA` | ACK scan | Maps stateful firewall rules; doesn't determine open/closed. |
| `-sN` | NULL scan | No flags set. Bypasses some firewalls. |
| `-sF` | FIN scan | Only FIN flag. Same purpose. |
| `-sX` | Xmas scan | FIN + PSH + URG flags ("lit up like a Xmas tree"). |
| `-sV` | Service/version detection | Banner grab. Tells you Apache 2.4.41. |
| `-O` | OS fingerprinting | Guesses Linux/Windows from TCP stack quirks. |
| `-A` | Aggressive | Combines `-sV -O` + scripts + traceroute. Very loud. |
| `-Pn` | No ping | Treats host as alive; bypasses ICMP-blocking firewalls. |
| `-T0`–`-T5` | Timing | T0 = paranoid (slow, evade IDS); T5 = insane (fastest). |

**NSE (Nmap Scripting Engine):** `--script=vuln`, `--script=smb-enum-users`, etc. NSE turns Nmap into a vulnerability scanner.

**Common SOC red-flag behavior:** A single source IP hitting hundreds of ports across many hosts inside short window = `-sS` SYN scan. Multiple SYNs without ACKs → half-open scan signature.

#### B. hping3 — *custom packet crafter*
Sends arbitrary TCP/UDP/ICMP packets. Used for:
- Firewall rule testing
- Manual SYN floods (DoS testing)
- Traceroute via TCP/UDP when ICMP is blocked
- Idle (zombie) scanning

`hping3 -S -p 80 192.168.1.10` → sends SYN to port 80.

#### C. Angry IP Scanner / Advanced IP Scanner
Lightweight cross-platform host discovery — pings IP ranges and gives MAC vendor, hostname, NetBIOS info. Beloved by IT staff, also abused by attackers post-compromise for internal recon.

#### D. Responder (a defender's nightmare)
Listens on a LAN and **answers LLMNR / NBT-NS / mDNS broadcast queries**, tricking Windows hosts into authenticating to it. Captures NTLMv2 hashes for offline cracking. Indicator: unexpected SMB traffic to a non-DC host.

#### E. Recon-ng
A **modular OSINT framework** in Python. Looks like Metasploit (`use module/...`, `set DOMAIN`, `run`). Modules pull from Shodan, GitHub, Whois, Bing, etc. — purely passive.

#### F. theHarvester
Pulls **emails, subdomains, hostnames, employee names** from public sources (Google, LinkedIn, Bing, DuckDuckGo, Shodan, certificate transparency). Used for phishing-target enumeration.

#### G. Maltego
GUI-driven OSINT and link-analysis tool. You drag "Transforms" onto entities (domain → DNS records → IPs → owners) to map relationships — perfect for visualizing attacker infrastructure.

#### H. Shodan / Censys
Search engines for **internet-facing devices**. You can search "port:23 country:US" to find Telnet boxes, or `org:"Acme Corp"` to map your own external attack surface. Both are read-only — purely passive.

#### I. WHOIS / DNS Tools
- `whois domain.com` → registrar, registrant, name servers.
- `dig` / `nslookup` → A, MX, NS, TXT records.
- `dnsenum`, `dnsrecon`, `fierce` → subdomain brute-force and zone-transfer attempts.
- **AXFR (zone transfer)** = full DNS dump. Should never succeed against an external authoritative DNS — if it does, that's a finding.

#### J. SMB / NetBIOS / SNMP Enumeration
- **enum4linux / enum4linux-ng** → null-session SMB enumeration (users, shares, password policy).
- **smbclient -L //host -N** → list shares anonymously.
- **snmpwalk -c public -v1 host** → if "public" community string still set → entire device config exfiltrated.

#### K. LDAP Enumeration
- **ldapsearch -x -h dc.example.com -b "dc=example,dc=com"** → if anonymous bind allowed, attacker reads AD users, groups, descriptions (often containing passwords!).
- **BloodHound + SharpHound** → graphs Active Directory privilege paths. Massive red-team / IR tool.

#### L. Web Enumeration
- **Nikto** → scans web servers for 6,700+ known vulnerable files / misconfigs.
- **Dirb / Dirbuster / Gobuster / ffuf** → directory & file brute-forcing.
- **WhatWeb / Wappalyzer** → fingerprints CMS, JS frameworks, server stacks.
- **Burp Suite / OWASP ZAP** → intercepting proxies for web-app enumeration & testing.

### 3. Common Ports You MUST Know Cold

| Port | Service | Why it matters |
|---|---|---|
| 20 / 21 | FTP | Cleartext creds |
| 22 | SSH | Remote shell, brute-force target |
| 23 | Telnet | Cleartext — should never be open |
| 25 | SMTP | Mail relay abuse |
| 53 | DNS | TCP for AXFR, UDP for queries |
| 67/68 | DHCP | Rogue DHCP attacks |
| 69 | TFTP | UDP, cisco config exfil |
| 80 / 443 | HTTP / HTTPS | Web |
| 88 | Kerberos | AD authentication |
| 110 | POP3 | Cleartext mail |
| 111 | RPCbind | Linux RPC |
| 123 | NTP | Amplification DDoS |
| 135 / 139 / 445 | RPC / NetBIOS / SMB | Windows lateral movement |
| 143 | IMAP | Mail |
| 161 / 162 | SNMP / SNMP-trap | Device enumeration |
| 389 / 636 | LDAP / LDAPS | Directory |
| 1433 | MS-SQL | Database |
| 1521 | Oracle | Database |
| 3306 | MySQL | Database |
| 3389 | RDP | Remote Desktop, brute-force target |
| 5432 | PostgreSQL | Database |
| 5985 / 5986 | WinRM (HTTP/HTTPS) | PowerShell remoting |
| 8080 / 8443 | Alt HTTP/HTTPS | Proxies, dev servers |

### 4. Output Formats You Will See

Nmap supports four output formats — the `-o` family:
- `-oN` Normal (human-readable)
- `-oX` XML (machine-readable, fed into reporting tools)
- `-oG` Greppable
- `-oA` All of the above (basename)

Most enterprise vuln management ingests Nmap **XML** to merge with Nessus output.

### 5. Detecting These Tools (Defender's View)

- **High SYN-to-SYN-ACK ratio** from a single source → SYN scan.
- **Sequential or random port hits across many hosts** in seconds → scanning.
- **LLMNR/NBT-NS spike on non-DC** → Responder.
- **Multiple failed SMB null sessions** → enum4linux.
- **DNS AXFR queries** to authoritative servers → zone transfer attempt.
- **SNMP queries with default community strings (public/private)** → snmpwalk.

---

## SOC L1 Analogy

You're triaging a Splunk alert: *"500 connection attempts from 10.0.5.42 to 10.0.10.0/24 in 90 seconds."* You pivot to your **Wireshark** capture for that source.

Filter `tcp.flags.syn==1 and tcp.flags.ack==0` → you see thousands of bare SYNs with no completion. **Diagnosis: Nmap `-sS` SYN scan**. You match this to MITRE ATT&CK **T1046 (Network Service Discovery)** under the **Discovery** tactic.

You enrich: is 10.0.5.42 a known scanner (Tenable Nessus appliance)? Cross-check the asset DB. If yes → false positive, tune rule. If no → escalate as internal recon, possible compromised host doing lateral movement.

That's the entire workflow: **alert → Wireshark filter → identify tool signature → MITRE mapping → asset context → escalate or close**.

---

## Mnemonics / Cheat Sheet

- **Nmap scan letters:** **"Sneaky Tactical UDP Acks Need Friends Xmas"** → `-sS, -sT, -sU, -sA, -sN, -sF, -sX`.
- **`-sS` = "Stealth / SYN / Sneaky"** (3 S's, easy to remember it's the half-open scan).
- **Top dangerous ports:** **"21, 22, 23, 25, 53, 80, 110, 139, 443, 445, 3389"** → mantra: *"FTP–SSH–Telnet–SMTP–DNS–HTTP–POP3–NetBIOS–HTTPS–SMB–RDP."*
- **Database ports**: **"1433–1521–3306–5432"** = "MS-Oracle-MySQL-Postgres" (alphabetical low → high).
- **SMB family triplet:** **135 / 139 / 445** → *"RPC sandwich, NetBIOS middle, SMB on top."*
- **Recon vs Scan vs Enum:** **"Look → Knock → Talk"** (Recon = look, Scan = knock, Enum = talk).
- **Responder targets 3 protocols:** **"LMN"** → **L**LMNR, **m**DNS, **N**BT-NS.
- **OSINT toolkit shortcut:** **"SHRMT"** → **S**hodan, t**H**eHarvester, **R**econ-ng, **M**altego, **T**heHarvester (just memorize the names).

---

## 5 Practice Questions

**Q1.** A SOC analyst sees the following Wireshark observation: source 10.10.5.7 sends thousands of TCP SYN packets to 192.168.20.0/24, but never sends an ACK after receiving SYN-ACKs. Which tool and scan type best match this behavior?
A. hping3 with ICMP flood
B. Nmap with `-sT` (TCP Connect) scan
C. Nmap with `-sS` (SYN/Stealth) scan
D. Responder LLMNR poisoning

**Q2.** During an internal assessment, a tester wants to enumerate Windows shares, users, and password policy from a Linux host without using credentials. Which tool is purpose-built for this?
A. Nikto
B. enum4linux
C. theHarvester
D. snmpwalk

**Q3.** An analyst is asked to discover all subdomains and email addresses publicly associated with `example.com` without sending any packets to the target's infrastructure. Which tool best satisfies the *passive* requirement?
A. Nmap with `-sV`
B. theHarvester
C. Gobuster
D. Hydra

**Q4.** While investigating an alert, you observe SMB traffic from workstation `WS-12` to a non-domain-controller laptop, immediately preceded by a flood of LLMNR and NBT-NS responses on the local subnet. Which tool's behavior is most consistent with this pattern?
A. Maltego
B. Recon-ng
C. Responder
D. Nikto

**Q5.** A security engineer needs to verify whether a perimeter firewall is statefully tracking connections, *without* trying to determine which ports are open or closed. Which Nmap scan is best suited?
A. `nmap -sS target`
B. `nmap -sA target`
C. `nmap -sV target`
D. `nmap -A target`

---

### Answer Key & Detailed Explanations

**Q1 — C. Nmap with `-sS` (SYN/Stealth) scan.**
A SYN scan deliberately *does not* complete the 3-way handshake — the scanner sends SYN, receives SYN-ACK to confirm "open," and never sends ACK. That is the textbook signature in Wireshark. `-sT` (B) would complete the handshake. ICMP flood (A) wouldn't show TCP SYNs. Responder (D) is a credential-capture LLMNR/NBT-NS tool, unrelated to TCP port discovery.

**Q2 — B. enum4linux.**
enum4linux automates SMB null-session enumeration against Windows hosts: users, shares, OS, password policy, domain SID. Nikto (A) is for web servers. theHarvester (C) is OSINT for emails/subdomains. snmpwalk (D) targets SNMP, not SMB.

**Q3 — B. theHarvester.**
The keyword is **passive** — no packets to the target. theHarvester pulls from search engines, certificate transparency, DNS data sources. Nmap (A) is active. Gobuster (C) actively brute-forces directories. Hydra (D) actively brute-forces logins.

**Q4 — C. Responder.**
Responder poisons LLMNR / NBT-NS / mDNS broadcasts and tricks Windows hosts into sending NTLMv2 hashes to it via SMB. The signature is exactly: a flood of LLMNR/NBT-NS replies followed by SMB authentication to an unexpected host. Maltego (A) and Recon-ng (B) are passive OSINT. Nikto (D) is web scanning.

**Q5 — B. `nmap -sA target`.**
The ACK scan (`-sA`) is specifically designed to map firewall rule sets — it determines whether ports are *filtered* or *unfiltered*, which reveals whether a firewall is stateful. It cannot determine open/closed (which the question explicitly excludes). `-sS` (A) determines open/closed. `-sV` (C) detects service versions on already-known-open ports. `-A` (D) is the aggressive bundle and is far too loud and broad for the stated purpose.

---

> **Section 22 takeaway for the exam:** Memorize Nmap flags cold — at least one question always tests them. Know which tools are *passive* (Shodan, Recon-ng, theHarvester, Maltego, WHOIS) vs *active* (Nmap, hping3, Nikto, enum4linux, snmpwalk). And lock in the port table — port-number identification questions are high-yield, low-effort points.
