# [Your Name] | Roll No: 04
# setup_lab.py — DNS Enumeration Tool | SKCT_04_DNSEnumerationTool

import subprocess, sys, datetime, os

ROLL_NUMBER = "04"

def log(msg):
    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] {msg}")

def run(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        log(f"  WARNING: {result.stderr.strip()}")
    else:
        log(f"  OK: {cmd}")
    return result.returncode == 0

def main():
    print("=" * 60)
    print(f"Roll No: {ROLL_NUMBER}  |  Timestamp: {datetime.datetime.now()}")
    print("  Stage 1 — Lab Setup")
    print("=" * 60)

    log("Creating project directory structure ...")
    for d in ["outputs", "logs", "screenshots", "reports"]:
        os.makedirs(d, exist_ok=True)
    log("Directories created: outputs/ logs/ screenshots/ reports/")

    log("Installing Python dependencies ...")
    packages = ["dnspython", "requests", "tabulate", "colorama"]
    for pkg in packages:
        run(f"{sys.executable} -m pip install {pkg} -q")

    log("Verifying network connectivity ...")
    run("ping -c 1 8.8.8.8")

    log("Verifying DNS tools ...")
    run("which dig || sudo apt-get install -y dnsutils -q")
    run("which nslookup || sudo apt-get install -y dnsutils -q")

    log(f"Python version: {sys.version.split()[0]}")
    log("Setup complete. Lab environment is ready.")
    print(f"\n[DONE] Roll No: {ROLL_NUMBER} | {datetime.datetime.now()}")

if __name__ == "__main__":
    main()
