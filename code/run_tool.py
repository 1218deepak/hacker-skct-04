# [Your Name] | Roll No: 04
# run_tool.py — DNS Enumeration Tool | SKCT_04_DNSEnumerationTool

import subprocess, sys, datetime, os

ROLL_NUMBER = "04"

def log(msg):
    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] {msg}")

def run_test(label, cmd):
    print(f"\n{'─'*55}")
    print(f"TEST CASE : {label}")
    print(f"CMD       : {cmd}")
    print(f"{'─'*55}")
    result = subprocess.run(cmd, shell=True, text=True)
    return result.returncode

def main():
    print("=" * 60)
    print(f"Roll No: {ROLL_NUMBER}  |  Timestamp: {datetime.datetime.now()}")
    print("  Stage 2 — Run Tool (3 Test Cases)")
    print("=" * 60)

    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tool_main.py")

    # TC-1: Full scan — all record types + zone transfer + subdomain brute-force
    log("Running TC-1: Full DNS scan — scanme.nmap.org")
    run_test(
        "TC-1: Full scan (scanme.nmap.org)",
        f"{sys.executable} {tool} scanme.nmap.org"
    )

    # TC-2: Specific record types only
    log("Running TC-2: MX, NS, TXT records — google.com")
    run_test(
        "TC-2: Specific record types (google.com --records MX NS TXT)",
        f"{sys.executable} {tool} google.com --records MX NS TXT"
    )

    # TC-3: Subdomain brute-force only
    log("Running TC-3: Subdomain brute-force — nmap.org")
    run_test(
        "TC-3: Subdomain brute-force (nmap.org --subdomains-only)",
        f"{sys.executable} {tool} nmap.org --subdomains-only"
    )

    log("All 3 test cases completed.")
    print(f"\n[DONE] Roll No: {ROLL_NUMBER} | {datetime.datetime.now()}")

if __name__ == "__main__":
    main()
