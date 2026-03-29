# student_name: [Your Name]
# roll_number: 04
# project_name: DNS Enumeration Tool
# date: 2025-01-20

import dns.resolver, dns.zone, dns.query, dns.reversename
import socket, sys, argparse, json, datetime, os

ROLL_NUMBER = "04"

def print_banner():
    print("=" * 60)
    print(f"  DNS Enumeration Tool  |  Roll No: {ROLL_NUMBER}")
    print(f"  Timestamp: {datetime.datetime.now()}")
    print("=" * 60)

def lookup_records(domain, record_types=None):
    if record_types is None:
        record_types = ["A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA"]
    results = {}
    for rtype in record_types:
        try:
            results[rtype] = [str(r) for r in dns.resolver.resolve(domain, rtype)]
        except Exception:
            results[rtype] = []
    return results

def attempt_zone_transfer(domain):
    out = []
    try:
        ns_records = dns.resolver.resolve(domain, "NS")
        for ns in ns_records:
            ns_host = str(ns).rstrip(".")
            try:
                ns_ip = socket.gethostbyname(ns_host)
                z = dns.zone.from_xfr(dns.query.xfr(ns_ip, domain, timeout=5))
                out.append({"nameserver": ns_host, "status": "SUCCESS",
                            "records": [str(n) for n in z.nodes.keys()][:20]})
            except Exception as e:
                out.append({"nameserver": ns_host, "status": f"FAILED — {e}"})
    except Exception as e:
        out.append({"status": f"NS lookup failed — {e}"})
    return out

WORDLIST = ["www","mail","ftp","smtp","pop","imap","webmail","admin","vpn",
            "api","dev","test","staging","blog","shop","portal","ns1","ns2",
            "m","cdn","mx","remote","lists"]

def bruteforce_subdomains(domain, wordlist=None):
    found = []
    for sub in (wordlist or WORDLIST):
        fqdn = f"{sub}.{domain}"
        try:
            ips = [str(r) for r in dns.resolver.resolve(fqdn, "A")]
            found.append({"subdomain": fqdn, "ips": ips})
        except Exception:
            pass
    return found

def reverse_lookup(ip):
    try:
        rev = dns.reversename.from_address(ip)
        return [str(r) for r in dns.resolver.resolve(rev, "PTR")]
    except Exception as e:
        return [f"No PTR record — {e}"]

def full_scan(domain):
    print(f"\n[*] Target : {domain}")
    report = {"roll_number": ROLL_NUMBER, "domain": domain,
              "timestamp": str(datetime.datetime.now()),
              "dns_records": {}, "zone_transfer": [], "subdomains": []}

    print("[*] DNS records ...")
    report["dns_records"] = lookup_records(domain)
    for rtype, vals in report["dns_records"].items():
        print(f"  [{rtype}] {', '.join(vals) if vals else 'no records'}")

    print("\n[*] Zone transfer ...")
    report["zone_transfer"] = attempt_zone_transfer(domain)
    for z in report["zone_transfer"]:
        print(f"  NS {z.get('nameserver','?')} → {z.get('status','?')}")

    print("\n[*] Subdomain brute-force ...")
    report["subdomains"] = bruteforce_subdomains(domain)
    for s in report["subdomains"]:
        print(f"  [FOUND] {s['subdomain']} → {', '.join(s['ips'])}")
    if not report["subdomains"]:
        print("  No subdomains discovered.")

    os.makedirs("outputs", exist_ok=True)
    fname = f"outputs/dns_report_{domain}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(fname, "w") as f:
        json.dump(report, f, indent=2)
    print(f"\n[+] Report saved → {fname}")
    return report

def main():
    print_banner()
    print(f"Roll No: {ROLL_NUMBER} | {datetime.datetime.now()}")
    parser = argparse.ArgumentParser(description="DNS Enumeration Tool — Roll 04")
    parser.add_argument("domain")
    parser.add_argument("--records", nargs="+", default=None)
    parser.add_argument("--reverse", metavar="IP")
    parser.add_argument("--subdomains-only", action="store_true")
    args = parser.parse_args()

    if args.reverse:
        print(f"\n[*] Reverse lookup for {args.reverse}:")
        for r in reverse_lookup(args.reverse):
            print(f"    {r}")
    elif args.subdomains_only:
        for s in bruteforce_subdomains(args.domain):
            print(f"  {s['subdomain']} → {', '.join(s['ips'])}")
    else:
        full_scan(args.domain)

if __name__ == "__main__":
    main()
