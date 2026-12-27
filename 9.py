logs = """[192.168.1.1] [200]
[10.0.0.5] [404]
[192.168.1.1] [200]
[8.8.8.8] [200]
[10.0.0.5] [200]"""

unique_ips = set()
ok_count = {}

for line in logs.splitlines():
    parts = line.split()
    if len(parts) < 2:
        continue

    ip = parts[0].strip("[]")
    status = parts[1].strip("[]")

    unique_ips.add(ip)

    if status == "200":
        ok_count[ip] = ok_count.get(ip, 0) + 1

print("Уникальные IP:", unique_ips)
print("Количество 200:", ok_count)