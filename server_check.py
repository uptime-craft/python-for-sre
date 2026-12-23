# uptimecraft - Day 3
# Checking multiple servers with a list and loop.

servers = [
    {"name": "web-01", "cpu": 42},
    {"name": "web-02", "cpu": 87},
    {"name": "db-01", "cpu": 93},
    {"name": "cache-01", "cpu": 65},
]

threshold = 80
alert_count = 0

for server in servers:
    name=server["name"]
    cpu=server["cpu"]
    if cpu > threshold:
        print(f"ALERT: {name} CPU at {cpu}%")
        alert_count +=1
    else:
        print(f"OK: {name} CPU at {cpu}%")

print(f"\nTotal servers: {len(servers)}")
print(f"Servers in alert: {alert_count}")