import json

# Load the JSON file
with open("servers.json", "r") as f:
    data = json.load(f)

print(f"Environment: {data['environment']}")

alert_count = 0
offline_count = 0

# Loop through each server in the JSON list
for server in data["servers"]:
    name = server["name"]
    cpu = server["cpu"]
    status = server["status"]

    # Check offline status first, then CPU threshold
    if status == "stopped":
        print(f"OFFLINE: {name}")
        offline_count += 1
    elif cpu > 80:
        print(f"ALERT: {name} CPU at {cpu}%")
        alert_count += 1
    else:
        print(f"OK: {name} CPU at {cpu}%")

# Final summary
print(f"\nTotal alerts: {alert_count}")
print(f"Total offline: {offline_count}")