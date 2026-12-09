#!/usr/bin/env python3
"""Generate PAN-OS (Panorama) CLI commands to add IPs to the malicious IP address group."""
 
import ipaddress
import re
from datetime import date
 
DEVICE_GROUP = "edge-fw"
ADDRESS_GROUP = "OH-Malicious-IPs-Block"
TAG = "Malicious-IP"
 
IP_PATTERN = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")
 
# Defanged dot styles from SOC alerts: [.] (.) {.} [dot] (dot) {dot}
DEFANG_PATTERN = re.compile(r"[\[\(\{]\s*(?:\.|dot)\s*[\]\)\}]", re.IGNORECASE)
 
 
def refang(text):
    """Turn defanged IPs like 213.152.162[.]29 back into 213.152.162.29."""
    return DEFANG_PATTERN.sub(".", text)
 
 
def main():
    print("\nWhat addresses do you need to add to the Malicious IP List?")
    print("\n(One per line. Press Enter on a blank line when done.)")
 
    ips = []
    while True:
        line = input("> ").strip()
        if not line:
            break
        # Pull out any IPs in the line, so pasted alert text works too
        found = IP_PATTERN.findall(refang(line))
        if not found:
            print(f"  \nNo IP address found in: {line}")
            continue
        for ip in found:
            try:
                addr = ipaddress.IPv4Address(ip)
            except ValueError:
                print(f"  \nNot a valid IPv4 address, skipped: {ip}")
                continue
            if not addr.is_global:
                print(f"  \nPrivate/reserved address, skipped: {ip}")
                continue
            if ip in ips:
                print(f"  \nDuplicate, skipped: {ip}")
            else:
                ips.append(ip)
 
    if not ips:
        print("\nNo addresses entered. Nothing to generate.")
        return
 
    today = date.today().isoformat()
    lines = []
    for ip in ips:
        lines.append(
            f"set device-group {DEVICE_GROUP} address MAL-{ip} tag {TAG} "
            f'description "Malicious IP - added {today}" ip-netmask {ip}/32'
        )
    for ip in ips:
        lines.append(
            f"set device-group {DEVICE_GROUP} address-group {ADDRESS_GROUP} static MAL-{ip}"
        )
 
    print(f"\n{len(ips)} address(es). Paste in config mode, then verify, commit, and push.\n")
    print("---------- copy below this line ----------")
    print("\n".join(lines))
    print("---------- copy above this line ----------")
    print(f"\nVerify with: show device-group {DEVICE_GROUP} address-group {ADDRESS_GROUP}")
 
 
if __name__ == "__main__":
    main()
 