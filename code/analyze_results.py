# [Your Name] | Roll No: 04
# analyze_results.py — DNS Enumeration Tool | SKCT_04_DNSEnumerationTool

import os, json, glob, datetime

ROLL_NUMBER = "04"

def log(msg):
    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] {msg}")

def analyze():
    print("=" * 60)
    print(f"Roll No: {ROLL_NUMBER}  |  Timestamp: {datetime.datetime.now()}")
    print("  Stage 3 — Analyze Results")
    print("=" * 60)

    # Look for reports in outputs/ relative to this script's location
    base = os.path.dirname(os.path.abspath(__file__))
    reports = glob.glob(os.path.join(base, "..", "outputs", "dns_report_*.json"))

    if not reports:
        log("No report files found in outputs/. Run run_tool.py first.")
        return

    log(f"Found {len(reports)} report(s). Parsing ...")
    all_data = []
    for path in sorted(reports):
        with open(path) as f:
            all_data.append(json.load(f))

    # Summary table header
    print(f"\n{'='*65}")
    print(f"{'Domain':<25} {'A Records':<22} {'Subdomains':>10} {'Zone XFR':>8}")
    print(f"{'─'*65}")

    for d in all_data:
        domain   = d.get("domain", "?")
        a_recs   = ", ".join(d.get("dns_records", {}).get("A", [])[:2]) or "—"
        subs     = len(d.get("subdomains", []))
        zt_ok    = any("SUCCESS" in str(z.get("status", ""))
                       for z in d.get("zone_transfer", []))
        print(f"{domain:<25} {a_recs:<22} {subs:>10} {'YES' if zt_ok else 'NO':>8}")

    print(f"{'='*65}\n")

    # Full detail per domain
    for d in all_data:
        print(f"[Domain: {d.get('domain','?')}]  scanned at {d.get('timestamp','?')}")
        for rtype, vals in d.get("dns_records", {}).items():
            if vals:
                print(f"  {rtype:6s}: {', '.join(vals[:3])}")
        subs = d.get("subdomains", [])
        if subs:
            print(f"  Subdomains found ({len(subs)}):")
            for s in subs:
                print(f"    → {s['subdomain']}  :  {', '.join(s['ips'])}")
        zt = d.get("zone_transfer", [])
        for z in zt:
            print(f"  Zone XFR {z.get('nameserver','?')} : {z.get('status','?')}")
        print()

    log("Analysis complete.")
    print(f"\n[DONE] Roll No: {ROLL_NUMBER} | {datetime.datetime.now()}")

if __name__ == "__main__":
    analyze()
