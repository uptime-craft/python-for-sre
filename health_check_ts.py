import psutil
from datetime import datetime

# Create readable timestamp: YYYY-MM-DD HH:MM:SS
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Measure real CPU over 1 second
cpu = psutil.cpu_percent(interval=1)

# Real memory percentage
mem = psutil.virtual_memory().percent

cpu_threshold = 80
mem_threshold = 70
alert_count = 0

if cpu > cpu_threshold:
    print(f"[{now}] ALERT: CPU at {cpu}% (limit: {cpu_threshold}%)")
    alert_count += 1
else:
    print(f"[{now}] OK: CPU at {cpu}%")

if mem > mem_threshold:
    print(f"[{now}] ALERT: Memory at {mem}% (limit: {mem_threshold}%)")
    alert_count += 1
else:
    print(f"[{now}] OK: Memory at {mem}%")

print(f"\nTotal alerts: {alert_count}")

# Write timestamped report to file
with open("health_report.txt", "w") as out:
    out.write(f"[{now}] CPU: {cpu}%\n")
    out.write(f"[{now}] Memory: {mem}%\n")
    out.write(f"[{now}] Total alerts: {alert_count}\n")