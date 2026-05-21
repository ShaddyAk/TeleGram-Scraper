# Section 22: Enumeration Tools

---

## Core Concept

Enumeration is the **active process of extracting detailed information** from a target system or network — usernames, machine names, shares, services, routing tables, DNS details, and more. It goes beyond simple scanning into actively querying systems to pull out specifics.

- **Scanning** = Driving down a street and noting which houses have lights on
- **Enumeration** = Knocking on the door, reading the nameplate, checking who lives there

---

## Detailed Breakdown

### 1. The Enumeration Methodology

```
Discovery -> Scanning -> Enumeration -> Exploitation
"What's out   "What ports   "What specific    "How do I
 there?"       are open?"    services, users   break in?"
                             exist?"
```

### 2. Passive vs. Active Enumeration

| Type | Description | Detection Risk | Example |
|------|-------------|---------------|---------|
| **Passive** | Gathering info WITHOUT touching target | Very Low | OSINT, Shodan, Google dorking |
| **Active** | Directly querying/probing target | High (leaves logs) | Nmap scans, SNMP queries, LDAP queries |

---

### 3. Core Enumeration Tools

| Tool | Primary Purpose | Protocol/Target |
|------|----------------|-----------------|
| **Nmap** | Port scanning, service/version detection, OS fingerprinting | TCP/UDP |
| **Nmap NSE** | Advanced enumeration via scripts | Varies |
| **hping3** | Packet crafting, firewall testing | TCP/UDP/ICMP |
| **Netcat (nc)** | Banner grabbing, port connectivity | TCP/UDP |
| **enum4linux** | Windows/Samba enumeration | SMB, NetBIOS, LDAP |
| **SNMPwalk** | SNMP enumeration | SNMP (UDP 161/162) |
| **dig / nslookup** | DNS enumeration | DNS (UDP/TCP 53) |
| **theHarvester** | Email, subdomain, IP harvesting | OSINT sources |
| **Recon-ng** | OSINT framework | Multiple sources |
| **BloodHound** | Active Directory attack path mapping | LDAP, Kerberos |
| **Nikto** | Web server enumeration | HTTP/HTTPS |
| **Gobuster** | Web directory/file enumeration | HTTP/HTTPS |

---

### 4. Nmap Deep Dive

#### Scan Types:

| Scan Type | Flag | How It Works | Stealth Level |
|-----------|------|-------------|---------------|
| **TCP SYN (Half-Open)** | `-sS` | Sends SYN, waits for SYN/ACK, sends RST | High |
| **TCP Connect** | `-sT` | Completes full 3-way handshake | Low |
| **UDP Scan** | `-sU` | Sends UDP packets | Slow |
| **FIN Scan** | `-sF` | Sends FIN flag only | High |
| **XMAS Scan** | `-sX` | Sends FIN+PSH+URG flags | High |
| **NULL Scan** | `-sN` | No flags set | High |
| **ACK Scan** | `-sA` | Maps firewall rules | Reconnaissance |
| **Ping Sweep** | `-sn` | Host discovery only | Discovery |

#### Key Nmap Options:

| Option | What It Does |
|--------|-------------|
| `-sV` | Version detection |
| `-O` | OS detection |
| `-sC` | Default scripts |
| `-A` | Aggressive (combines -sV, -O, -sC, traceroute) |
| `-p-` | Scan ALL 65,535 ports |
| `-T0` to `-T5` | Timing (0=paranoid, 5=insane) |
| `--script=vuln` | Vulnerability detection scripts |

#### NSE Categories:

| Category | Purpose |
|----------|---------|
| `auth` | Authentication scripts |
| `brute` | Brute-force attacks |
| `default` | Safe, useful scripts (-sC) |
| `discovery` | Service enumeration |
| `exploit` | Exploitation attempts |
| `vuln` | Vulnerability checks |

---

### 5. DNS Enumeration

#### DNS Record Types:

| Record | Contains | Attacker Interest |
|--------|---------|-------------------|
| **A** | Domain -> IPv4 | Find server IPs |
| **AAAA** | Domain -> IPv6 | Find IPv6 servers |
| **MX** | Mail server | Target email |
| **NS** | Name servers | DNS infrastructure |
| **CNAME** | Alias | Related hosts |
| **TXT** | Arbitrary text (SPF, DKIM) | Email security configs |
| **PTR** | IP -> Domain (reverse) | Map IPs to hostnames |
| **SOA** | Zone admin info | Admin emails |

#### DNS Zone Transfer (AXFR):

A misconfigured DNS server allowing anyone to request a complete copy of all DNS records.

**Tool:** `dig axfr @ns1.target.com target.com`

---

### 6. SNMP Enumeration

**SNMP Versions:**

| Version | Authentication | Encryption | Security |
|---------|---------------|------------|----------|
| **SNMPv1** | Community string (plaintext) | None | Terrible |
| **SNMPv2c** | Community string (plaintext) | None | Terrible |
| **SNMPv3** | Username/password | DES/AES | Acceptable |

**Default Community Strings:** `public` (read-only), `private` (read-write)

**Tool:** `snmpwalk -v2c -c public 192.168.1.1`

---

### 7. SMB/NetBIOS Enumeration

**Key Ports:**
- TCP 139 — NetBIOS Session Service (older)
- TCP 445 — Direct SMB (modern)
- UDP 137 — NetBIOS Name Service
- UDP 138 — NetBIOS Datagram Service

**enum4linux:** `enum4linux -a 192.168.1.50` (enumerates users, shares, policies, groups)

**Null Sessions:** Anonymous connections to Windows systems that leak information without credentials.

---

### 8. LDAP Enumeration

**Ports:** TCP 389 (LDAP), TCP 636 (LDAPS — encrypted)

Exposes: Complete user directory, group memberships, computer accounts, OUs.

**BloodHound:** Maps Active Directory attack paths — "shortest path to Domain Admin."

---

### 9. Web Enumeration

| Tool | Finds |
|------|-------|
| **Nikto** | Web server misconfigurations, vulnerabilities |
| **Gobuster/dirb** | Hidden directories and files |
| **WhatWeb** | Technology stack identification |
| **Burp Suite** | Comprehensive web app analysis |

---

### 10. OSINT Tools

| Tool | Purpose |
|------|---------|
| **theHarvester** | Emails, subdomains, IPs from search engines |
| **Recon-ng** | Modular OSINT framework |
| **Maltego** | Visual relationship mapping |
| **Shodan** | Search engine for internet-connected devices |

---

### 11. Detection: Spotting Enumeration in Your SOC

| Enumeration Type | What to Look For |
|-----------------|------------------|
| **Port Scanning** | Single IP hitting many ports rapidly |
| **DNS Zone Transfer** | AXFR queries from non-NS servers |
| **SNMP Brute Force** | Many SNMP requests with different community strings |
| **SMB Enumeration** | Null session connections, IPC$ access |
| **LDAP Enumeration** | Large LDAP queries from workstations |
| **Web Enumeration** | Rapid 404 errors, suspicious user-agents |

**Splunk Example (detecting port scan):**
```
index=firewall | stats dc(dest_port) as unique_ports by src_ip | where unique_ports > 100
```

---

## Mnemonics/Cheat Sheet

| Concept | Mnemonic |
|---------|----------|
| Nmap SYN scan | `-sS` = "Sneaky Scan" |
| XMAS scan flags | FPU = FIN+PSH+URG ("Festive Party is Up") |
| SNMP defaults | "Public reads, Private writes" |
| SNMP ports | 161 (manage), 162 (trap/notify) |
| SMB ports | 139 (old NetBIOS), 445 (modern direct SMB) |
| LDAP ports | 389 (plain), 636 (secure) |
| Zone Transfer | AXFR = "All Xtra Files Revealed" |
| Nmap timing | T0=Tortoise, T5=Turbo |

### Critical Port Numbers:

| Port | Service |
|------|---------|
| 20/21 | FTP |
| 22 | SSH |
| 23 | Telnet |
| 25 | SMTP |
| 53 | DNS |
| 80 | HTTP |
| 88 | Kerberos |
| 110 | POP3 |
| 135 | MS-RPC |
| 137-139 | NetBIOS |
| 143 | IMAP |
| 161/162 | SNMP |
| 389 | LDAP |
| 443 | HTTPS |
| 445 | SMB |
| 636 | LDAPS |
| 1433 | MS-SQL |
| 3306 | MySQL |
| 3389 | RDP |
| 5432 | PostgreSQL |

---

## 5 Practice Questions

### Question 1
A pentester needs to identify user accounts on a Windows DC without credentials, attempting an anonymous IPC$ connection. Which tool BEST describes this?

A) Nmap SYN scan against port 445  
B) Null session enumeration using enum4linux  
C) SNMP walk using "private" community string  
D) DNS zone transfer using dig

### Question 2
A SOC analyst sees a single internal IP connect to ports 21,22,23,25,53,80,110,139,443,445,3389 on a server in 3 seconds. No data transmitted. Which Nmap scan type?

A) `nmap -sU` (UDP scan)  
B) `nmap -sT` (TCP Connect)  
C) `nmap -sS` (SYN scan)  
D) `nmap -sV` (Version scan)

### Question 3
A network switch responds to SNMP queries using default "public" over SNMPv2c. What is the GREATEST security concern?

A) Excessive bandwidth consumption  
B) SNMPv2c transmits community strings in plaintext, allowing interception and unauthorized access  
C) Automatic firmware updates via SNMP  
D) SNMP incompatibility with modern switches

### Question 4
A team wants to passively gather emails and subdomains WITHOUT interacting with the target. Which tool is BEST?

A) Nmap with NSE scripts  
B) enum4linux  
C) theHarvester  
D) Wireshark

### Question 5
Numerous DNS AXFR queries from an external IP are being rejected by the DNS server. What was attempted?

A) DoS attack against DNS  
B) Zone transfer to obtain complete DNS records  
C) DNS cache poisoning  
D) Recursive DNS query for internal hostname

---

## Answer Key

**Q1: B)** Null session enumeration using enum4linux — anonymous IPC$ connection to extract user accounts.

**Q2: C)** SYN scan — rapid port probing with no data (SYN only, never completes handshake).

**Q3: B)** SNMPv2c sends everything in plaintext + default "public" string = anyone can read device config.

**Q4: C)** theHarvester queries public sources (Google, Bing, LinkedIn) without touching target infrastructure.

**Q5: B)** AXFR = zone transfer request. External parties attempting this are trying to enumerate all DNS records.
