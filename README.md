📖 Table of Contents

    Overview

    Features

    Repository Structure

    General Setup

    Projects 1–30 – Full List

    Project 31 – CyberForge Unified Launcher

    Quick Start

    Contributing

    License

🔐 Overview

CyberForge is a comprehensive suite of 30 real‑world cybersecurity tools covering network security, system hardening, threat detection, OSINT, forensics, wireless auditing, cloud security, and much more.
All tools are self‑contained, open‑source, and designed to run on Kali Linux (or any Debian‑based distribution).

The suite includes a unified launcher (cyberforge_ultimate.py) that provides a single menu to launch any tool instantly – no need to remember folder names or commands.
✨ Features

    30 advanced security tools – each is a production‑ready Python script.

    Unified launcher – run one file, choose a tool, and go.

    Real‑world focus – tools mirror what security professionals use daily.

    Open‑source – all code is free to use, modify, and distribute.

    Self‑contained – each project has its own directory and dependencies.

    Professional output – HTML reports, live dashboards, and structured logs.

📁 Repository Structure
text

cyberforge/
├── project01_mapper/
│   └── mapper.py
├── project02_nids/
│   └── nids.py
├── project03_honeypot/
│   └── honeypot.py
├── project04_auditor/
│   └── cis_auditor.py
├── project05_osint/
│   └── osint_recon_advanced.py
├── project06_cloud_scanner/
│   └── cloud_config_scanner.py
├── project07_siem/
│   └── siem_engine.py
├── project08_email_validator/
│   └── email_validator.py
├── project09_vault/
│   └── vault_server.py
├── project10_recon/
│   └── recon_pipeline.py
├── project11_malware_traffic/
│   └── pcap_analyzer.py
├── project12_waf/
│   └── waf_proxy.py
├── project13_jwt/
│   └── jwt_manager.py
├── project14_frida/
│   └── frida_hook.py
├── project15_ad_mapper/
│   └── ad_mapper.py
├── project16_soar/
│   └── soar_engine.py
├── project17_ransomware/
│   ├── ransomware_sim.py
│   ├── dashboard.py
│   └── file_monitor.py
├── project18_wireless/
│   ├── wpa_capture.py
│   ├── wpa_cracker.py
│   └── dashboard.py
├── project19_forensics/
│   └── forensics_imager.py
├── project20_fuzzer/
│   └── fuzzer.py
├── project21_container_scanner/
│   └── k8s_scanner.py
├── project22_cracker/
│   ├── coordinator.py
│   └── worker.py
├── project23_dns_tunnel/
│   └── dns_tunnel_detector.py
├── project24_osint_scraper/
│   └── social_scraper.py
├── project25_ssl_tester/
│   └── ssl_tester.py
├── project26_phishing_cloner/
│   └── phish_cloner.py
├── project27_cvss/
│   └── cvss_prioritizer.py
├── project28_edr/
│   ├── edr_sim.py
│   ├── dashboard_edr.py
│   └── templates/
├── project29_threat_intel/
│   └── stix_aggregator.py
├── project30_dashboard/
│   ├── dashboard_backend.py
│   ├── data_generator.py
│   └── templates/
├── cyberforge_ultimate.py   # Unified launcher (Project 31)
└── README.md                # This file

🔧 General Setup

    Clone the repository:
    bash

git clone https://github.com/yourusername/cyberforge.git
cd cyberforge

Make the launcher executable:
bash

chmod +x cyberforge_ultimate.py

Install system dependencies (Kali/Debian):
bash

sudo apt update
sudo apt install nmap aircrack-ng hashcat redis-server trivy openssl chromium-chromedriver

Install Python dependencies (per project or globally):
bash

pip install -r requirements.txt   # See each project's requirements

Run the suite:
bash

./cyberforge_ultimate.py

📋 Projects 1–30 – Full List
#	Project Name	Description
01	Intelligent Network Mapper & Vuln Predictor	Scans networks, extracts services, queries NVD for CVEs, generates HTML report.
02	Real‑time Anomaly Detection Engine (NIDS)	Uses Scapy + Isolation Forest to detect network anomalies in real time.
03	Multi‑Protocol Honeypot with Attack Analytics	Emulates SSH/HTTP, logs attacks, enriches with GeoIP.
04	CIS Benchmark Auditor for Linux/Windows	Checks system configurations against CIS benchmarks.
05	OSINT Recon‑NG (Passive DNS + Email Harvester)	Enumerates subdomains, DNS records, WHOIS, and emails (free sources).
06	Cloud Security Posture Checker (IaC Scanner)	Scans Terraform/K8s files for misconfigurations using Checkov.
07	SIEM Correlation Engine (MITRE ATT&CK Mapping)	Correlates logs, maps alerts to MITRE ATT&CK techniques.
08	Email Threat Intel Validator (SPF/DKIM/DMARC)	Validates email authentication records and headers.
09	Enterprise Password Vault with Auto‑Rotation	Encrypted vault with REST API and automatic secret rotation.
10	Automated Bug Bounty Recon Pipeline	Subdomain enumeration + httpx probing + screenshots + HTML report.
11	Malware Traffic Analysis (PCAP to Zeek Logs)	Parses PCAPs with Scapy, extracts connections/DNS/HTTP, detects anomalies.
12	Web Application Firewall (WAF) – Python Lightweight	Reverse‑proxy WAF with regex rules, blocks SQLi/XSS, live dashboard.
13	OAuth2 / JWT Secure Session Manager	JWT access/refresh token system with rotation and logout.
14	Android Dynamic Analysis (Frida Scripting)	Hooks Android apps with Frida, bypasses SSL pinning, logs crypto.
15	Active Directory Attack Path Mapper (BloodHound API)	Generates BloodHound‑compatible CSV files (mock or real LDAP).
16	SOAR – Incident Response Playbook Automator	REST‑based SOAR with YAML playbooks, shell/Slack/email actions.
17	Ransomware Simulator & File Integrity Monitor	AES encryption simulation + inotify‑based anomaly detection.
18	Wireless Auditing Toolkit (WPA Handshake Capturer)	Captures WPA handshakes, cracks with aircrack‑ng.
19	Forensics Imager (DD/EWF with Hashing)	Bit‑perfect disk imaging with MD5/SHA‑256 hashes and metadata.
20	Network Fuzzer (Protocol Agnostic)	Fuzzes any TCP protocol using Boofuzz (mutations, byte flipping).
21	Container Security Scanner (Kubernetes)	Scans Docker images with Trivy, generates HTML CVE report.
22	Distributed Password Cracking Worker (Hashcat + Redis)	Splits wordlist into Redis jobs, workers crack with Hashcat.
23	DNS Tunneling Detector (Traffic Analysis)	Sniffs DNS, computes entropy, alerts on tunneling/rate anomalies.
24	Social Media OSINT Scraper (Twitter/LinkedIn)	Scrapes public profiles with Selenium, falls back to simulation.
25	SSL/TLS Security Tester (Heartbleed/Poodle)	Tests Heartbleed, POODLE, weak ciphers, protocols via Nmap/OpenSSL.
26	Phishing Kit Cloner (URL & Page Analysis)	Downloads pages, analyses forms, images, scripts for phishing signs.
27	Vulnerability Prioritization Engine (CVSS v3.1)	Computes CVSS scores from JSON, prioritises, generates HTML report.
28	Endpoint Detection & Response (EDR) Simulator	Monitors processes, detects suspicious patterns (nmap, mimikatz).
29	Threat Intel Feed Aggregator (STIX/TAXII)	Fetches indicators from TAXII (or mock), stores in SQLite.
30	Unified Security Dashboard (Flask + React)	Live dashboard with alerts, stats, charts, and real‑time updates.
🚀 Project 31 – CyberForge Unified Launcher

Purpose
A single‑file launcher that presents a menu of all 30 tools. Select a number, and the corresponding tool runs automatically.

Features

    Clean ASCII banner.

    Automatic detection of project folders (default: ~/Desktop/).

    Returns to menu after each tool exits.

    Handles Ctrl+C gracefully.

    Easily extensible.

Usage
bash

./cyberforge_ultimate.py

Then type the number of the tool you want to launch.

Example
text

Enter your choice: 30

Launches the Unified Security Dashboard.
🧪 Quick Start
bash

# Clone the repository
git clone https://github.com/yourusername/cyberforge.git
cd cyberforge

# Make the launcher executable
chmod +x cyberforge_ultimate.py

# Install system dependencies (Kali example)
sudo apt update
sudo apt install nmap aircrack-ng hashcat redis-server trivy openssl chromium-chromedriver

# Install Python dependencies for a specific project (e.g., Project 30)
cd project30_dashboard
pip install flask flask-socketio jinja2

# Return to root and launch the suite
cd ..
./cyberforge_ultimate.py

🤝 Contributing

Contributions are welcome!

    Fork the repository.

    Create a new branch for your feature.

    Test your changes.

    Open a pull request with a clear description.


🙏 Acknowledgments

Built with Python, open‑source libraries, and the love of cybersecurity.
Special thanks to the developers of Nmap, Scapy, Frida, Boofuzz, Hashcat, Trivy, BloodHound, and all the other tools that make this suite possible.
