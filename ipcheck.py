import ipaddress

seen = set()
invalid = 0
duplicates = 0

with open("ips.txt") as f:
    for line_number, line in enumerate(f, start=1):
        text = line.strip()
        if not text:
            continue

        try:
            if "/" in text:
                ip = ipaddress.ip_network(text, strict=False)
            else:
                ip = ipaddress.ip_address(text)
        except ValueError:
          print(f"Line {line_number}: INVALID {text}")
          invalid += 1
          continue

        if ip in seen:
            print(f"Line {line_number}: DUPLICATE {ip}")
            duplicates += 1
            continue


        seen.add(ip)
        scope = "private" if ip.is_private else "public"
        print(f"Line {line_number}: IPv{ip.version} {ip} ({scope})")

print(f"Unique: {len(seen)}, Invalid IPs: {invalid}, Duplicates: {duplicates}")