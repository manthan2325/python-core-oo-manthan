logs = [
    '10.0.0.1 GET /home 200',
    '10.0.0.2 POST /pay 500',
    '10.0.0.3 GET /cart 502',
    '10.0.0.2 GET /pay 503'
]

ips = set()

for line in logs:

    ip = line.split()[0]
    status = int(line.split()[3])

    if status >= 500:
        ips.add(ip)

ips = sorted(ips)

counts = {}

for ip in ips:
    count = 0

    for line in logs:
        ipe = line.split()[0]
        status = int(line.split()[3])
        
        if ipe == ip and status >= 500:
            count += 1
    counts[ip] = count


print("ips=", ips)
print("counts=", counts)