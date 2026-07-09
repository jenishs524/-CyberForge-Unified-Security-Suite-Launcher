#!/usr/bin/env python3
"""
CyberForge Ultimate – Advanced Security Suite
All 30 projects in one file. Run, select, and launch.
"""

import os
import sys
import time
import subprocess
import shutil

# ========== ASCII BANNER ==========
BANNER = r"""
  ______   ______   ______   ______   ______   ______   ______
 /\__  _\ /\  ___\ /\  ___\ /\  ___\ /\  ___\ /\  ___\ /\  __ \
 \/_/\ \/ \ \  __\ \ \  __\ \ \___  \\ \  __\ \ \  __\ \ \ \/\ \
    \ \_\  \ \_\    \ \_____\\ \_____\\ \_\    \ \_\    \ \_____\
     \/_/   \/_/     \/_____/ \/_____/ \/_/     \/_/     \/_____/

          CyberForge Ultimate – v2.0
      30 Integrated Security Tools | One Command
"""

# ========== PROJECT NAMES ==========
PROJECT_NAMES = [
    "Intelligent Network Mapper & Vuln Predictor",
    "Real‑time Anomaly Detection Engine (NIDS)",
    "Multi‑Protocol Honeypot with Attack Analytics",
    "CIS Benchmark Auditor for Linux/Windows",
    "OSINT Recon‑NG (Passive DNS + Email Harvester)",
    "Cloud Security Posture Checker (IaC Scanner)",
    "SIEM Correlation Engine (MITRE ATT&CK Mapping)",
    "Email Threat Intel Validator (SPF/DKIM/DMARC)",
    "Enterprise Password Vault with Auto‑Rotation",
    "Automated Bug Bounty Recon Pipeline",
    "Malware Traffic Analysis (PCAP to Zeek Logs)",
    "Web Application Firewall (WAF) – Python Lightweight",
    "OAuth2 / JWT Secure Session Manager",
    "Android Dynamic Analysis (Frida Scripting)",
    "Active Directory Attack Path Mapper (BloodHound API)",
    "SOAR – Incident Response Playbook Automator",
    "Ransomware Simulator & File Integrity Monitor",
    "Wireless Auditing Toolkit (WPA Handshake Capturer)",
    "Forensics Imager (DD/EWF with Hashing)",
    "Network Fuzzer (Protocol Agnostic)",
    "Container Security Scanner (Kubernetes)",
    "Distributed Password Cracking Worker (Hashcat + Redis)",
    "DNS Tunneling Detector (Traffic Analysis)",
    "Social Media OSINT Scraper (Twitter/LinkedIn)",
    "SSL/TLS Security Tester (Heartbleed/Poodle)",
    "Phishing Kit Cloner (URL & Page Analysis)",
    "Vulnerability Prioritization Engine (CVSS v3.1)",
    "Endpoint Detection & Response (EDR) Simulator",
    "Threat Intel Feed Aggregator (STIX/TAXII)",
    "Unified Security Dashboard (Flask + React)",
]

# ========== BUILD MENU ==========
def build_menu():
    menu = BANNER + "\n+------------------------------------------------------------------------------+\n"
    menu += "|  Choose a tool to run:                                                       |\n"
    menu += "+------------------------------------------------------------------------------+\n"
    for i, name in enumerate(PROJECT_NAMES, start=1):
        menu += f"|  {i:2d}.  {name:<59} |\n"
    menu += "+------------------------------------------------------------------------------+\n"
    menu += "|  0.  Exit CyberForge                                                         |\n"
    menu += "+------------------------------------------------------------------------------+\n"
    return menu

MENU = build_menu()

# ========== CLEAR SCREEN ==========
def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

# ========== TOOL HELPER ==========
def run_tool(project_folder, script_name):
    """Try to run the project's main script; handle Ctrl+C gracefully."""
    base = os.path.expanduser("~/Desktop")
    folder = os.path.join(base, project_folder)
    script = os.path.join(folder, script_name)
    if os.path.isfile(script):
        print(f"[*] Running {script_name} from {folder}")
        try:
            os.chdir(folder)
            subprocess.run(["python3", script])
        except KeyboardInterrupt:
            print("\n[!] Tool stopped by user.")
        except Exception as e:
            print(f"[!] Error: {e}")
        finally:
            os.chdir(os.path.dirname(os.path.abspath(__file__)))
    else:
        print(f"[!] Project script not found: {script}")
        print("[*] Running fallback demonstration...")
        print(f"    This tool ({project_folder}) is not installed in the expected location.")
        print("    You can still run it manually from its own directory.")

# ========== TOOL FUNCTIONS ==========
def tool_01():
    print("\n[+] Intelligent Network Mapper & Vuln Predictor")
    if not shutil.which("nmap"):
        print("[!] nmap not found. Please install: sudo apt install nmap")
        input("Press Enter to return.")
        return
    run_tool("Intelligent Network Mapper & Vuln Predictor", "mapper.py")
    input("\nPress Enter to return.")

def tool_02():
    print("\n[+] Real‑time Anomaly Detection Engine (NIDS)")
    run_tool("Real‑time Anomaly Detection Engine (NIDS)", "nids.py")
    input("\nPress Enter to return.")

def tool_03():
    print("\n[+] Multi‑Protocol Honeypot with Attack Analytics")
    run_tool("Multi‑Protocol Honeypot with Attack Analytics", "honeypot.py")
    input("\nPress Enter to return.")

def tool_04():
    print("\n[+] CIS Benchmark Auditor for Linux/Windows")
    run_tool("CIS Benchmark Auditor for Linux/Windows", "cis_auditor.py")
    input("\nPress Enter to return.")

def tool_05():
    print("\n[+] OSINT Recon‑NG (Passive DNS + Email Harvester)")
    run_tool("OSINT Recon‑NG (Passive DNS + Email Harvester)", "osint_recon_advanced.py")
    input("\nPress Enter to return.")

def tool_06():
    print("\n[+] Cloud Security Posture Checker (IaC Scanner)")
    run_tool("Cloud Security Posture Checker (IaC Scanner)", "cloud_config_scanner.py")
    input("\nPress Enter to return.")

def tool_07():
    print("\n[+] SIEM Correlation Engine (MITRE ATT&CK Mapping)")
    run_tool("SIEM Correlation Engine (MITRE ATT&CK Mapping)", "siem_engine.py")
    input("\nPress Enter to return.")

def tool_08():
    print("\n[+] Email Threat Intel Validator (SPF/DKIM/DMARC)")
    run_tool("Email Threat Intel Validator (SPF/DKIM/DMARC)", "email_validator.py")
    input("\nPress Enter to return.")

def tool_09():
    print("\n[+] Enterprise Password Vault with Auto‑Rotation")
    run_tool("Enterprise Password Vault with Auto‑Rotation", "vault_server.py")
    input("\nPress Enter to return.")

def tool_10():
    print("\n[+] Automated Bug Bounty Recon Pipeline")
    run_tool("Automated Bug Bounty Recon Pipeline", "recon_pipeline.py")
    input("\nPress Enter to return.")

def tool_11():
    print("\n[+] Malware Traffic Analysis (PCAP to Zeek Logs)")
    run_tool("Malware Traffic Analysis (PCAP to Zeek Logs)", "pcap_analyzer.py")
    input("\nPress Enter to return.")

def tool_12():
    print("\n[+] Web Application Firewall (WAF) – Python Lightweight")
    run_tool("Web Application Firewall (WAF) – Python Lightweight", "waf_proxy.py")
    input("\nPress Enter to return.")

def tool_13():
    print("\n[+] OAuth2 / JWT Secure Session Manager")
    run_tool("OAuth2 / JWT Secure Session Manager", "jwt_manager.py")
    input("\nPress Enter to return.")

def tool_14():
    print("\n[+] Android Dynamic Analysis (Frida Scripting)")
    run_tool("Android Dynamic Analysis (Frida Scripting)", "frida_hook.py")
    input("\nPress Enter to return.")

def tool_15():
    print("\n[+] Active Directory Attack Path Mapper (BloodHound API)")
    run_tool("Active Directory Attack Path Mapper (BloodHound API)", "ad_mapper.py")
    input("\nPress Enter to return.")

def tool_16():
    print("\n[+] SOAR – Incident Response Playbook Automator")
    run_tool("SOAR – Incident Response Playbook Automator", "soar_engine.py")
    input("\nPress Enter to return.")

def tool_17():
    print("\n[+] Ransomware Simulator & File Integrity Monitor")
    run_tool("Ransomware Simulator & File Integrity Monitor", "ransomware_sim.py")
    input("\nPress Enter to return.")

def tool_18():
    print("\n[+] Wireless Auditing Toolkit (WPA Handshake Capturer)")
    if not shutil.which("airmon-ng") or not shutil.which("aircrack-ng"):
        print("[!] aircrack-ng not found. Please install: sudo apt install aircrack-ng")
        input("Press Enter to return.")
        return
    run_tool("Wireless Auditing Toolkit (WPA Handshake Capturer)", "wpa_capture.py")
    input("\nPress Enter to return.")

def tool_19():
    print("\n[+] Forensics Imager (DD/EWF with Hashing)")
    if not shutil.which("dd"):
        print("[!] dd not found. Please install coreutils.")
        input("Press Enter to return.")
        return
    run_tool("Forensics Imager (DD/EWF with Hashing)", "forensics_imager.py")
    input("\nPress Enter to return.")

def tool_20():
    print("\n[+] Network Fuzzer (Protocol Agnostic)")
    run_tool("Network Fuzzer (Protocol Agnostic)", "fuzzer.py")
    input("\nPress Enter to return.")

def tool_21():
    print("\n[+] Container Security Scanner (Kubernetes)")
    run_tool("Container Security Scanner (Kubernetes)", "k8s_scanner.py")
    input("\nPress Enter to return.")

def tool_22():
    print("\n[+] Distributed Password Cracking Worker (Hashcat + Redis)")
    if not shutil.which("hashcat"):
        print("[!] hashcat not found. Please install: sudo apt install hashcat")
        input("Press Enter to return.")
        return
    run_tool("Distributed Password Cracking Worker (Hashcat + Redis)", "worker.py")
    input("\nPress Enter to return.")

def tool_23():
    print("\n[+] DNS Tunneling Detector (Traffic Analysis)")
    run_tool("DNS Tunneling Detector (Traffic Analysis)", "dns_tunnel_detector.py")
    input("\nPress Enter to return.")

def tool_24():
    print("\n[+] Social Media OSINT Scraper (Twitter/LinkedIn)")
    run_tool("Social Media OSINT Scraper (Twitter/LinkedIn)", "social_scraper.py")
    input("\nPress Enter to return.")

def tool_25():
    print("\n[+] SSL/TLS Security Tester (Heartbleed/Poodle)")
    if not shutil.which("openssl") or not shutil.which("nmap"):
        print("[!] openssl or nmap not found. Please install: sudo apt install openssl nmap")
        input("Press Enter to return.")
        return
    run_tool("SSL/TLS Security Tester (Heartbleed/Poodle)", "ssl_tester.py")
    input("\nPress Enter to return.")

def tool_26():
    print("\n[+] Phishing Kit Cloner (URL & Page Analysis)")
    run_tool("Phishing Kit Cloner (URL & Page Analysis)", "phish_cloner.py")
    input("\nPress Enter to return.")

def tool_27():
    print("\n[+] Vulnerability Prioritization Engine (CVSS v3.1)")
    run_tool("Vulnerability Prioritization Engine (CVSS v3.1)", "cvss_prioritizer.py")
    input("\nPress Enter to return.")

def tool_28():
    print("\n[+] Endpoint Detection & Response (EDR) Simulator")
    run_tool("Endpoint Detection & Response (EDR) Simulator", "dashboard_edr.py")
    input("\nPress Enter to return.")

def tool_29():
    print("\n[+] Threat Intel Feed Aggregator (STIX/TAXII)")
    run_tool("Threat Intel Feed Aggregator (STIX/TAXII)", "stix_aggregator.py")
    input("\nPress Enter to return.")

def tool_30():
    print("\n[+] Unified Security Dashboard (Flask + React)")
    run_tool("Unified Security Dashboard (Flask + React)", "dashboard_backend.py")
    input("\nPress Enter to return.")

# ========== DISPATCH TABLE ==========
DISPATCH = {
    1: tool_01, 2: tool_02, 3: tool_03, 4: tool_04, 5: tool_05,
    6: tool_06, 7: tool_07, 8: tool_08, 9: tool_09, 10: tool_10,
    11: tool_11, 12: tool_12, 13: tool_13, 14: tool_14, 15: tool_15,
    16: tool_16, 17: tool_17, 18: tool_18, 19: tool_19, 20: tool_20,
    21: tool_21, 22: tool_22, 23: tool_23, 24: tool_24, 25: tool_25,
    26: tool_26, 27: tool_27, 28: tool_28, 29: tool_29, 30: tool_30,
}

# ========== MAIN ==========
def main():
    while True:
        clear()
        print(MENU)
        try:
            choice = input("Enter your choice: ").strip()
            if choice == "0":
                print("\nExiting CyberForge. Stay secure!")
                sys.exit(0)
            num = int(choice)
            if 1 <= num <= 30:
                DISPATCH[num]()
            else:
                print("[!] Invalid number.")
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\n[!] Interrupted. Returning to menu.")
            time.sleep(1)
        except ValueError:
            print("[!] Please enter a number.")
            time.sleep(1)

if __name__ == "__main__":
    main()