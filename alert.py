# uptimecraft - Day 2
# The logic behind every monitoring alert.

cpu_usage = 85
threshold = 80

if cpu_usage > threshold:
    print(f"ALERT: CPU at {cpu_usage}% (limit: {threshold}%)")
else:
    print(f"OK: CPU at {cpu_usage}%")