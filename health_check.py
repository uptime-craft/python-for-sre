import psutil

# Measure real CPU over 1 second
cpu = psutil.cpu_percent(interval=1)

# Real memory percentage
mem = psutil.virtual_memory().percent

# Thresholds
cpu_threshold = 80
mem_threshold = 70
alert_count = 0

# Check CPU
if cpu > cpu_threshold:
    print(f"ALERT: CPU at {cpu}% (limit: {cpu_threshold}%)")
    alert_count += 1
else:
    print(f"OK: CPU at {cpu}%")

# Check memory
if mem > mem_threshold:
    print(f"ALERT: Memory at {mem}% (limit: {mem_threshold}%)")
    alert_count += 1
else:
    print(f"OK: Memory at {mem}%")

# Final summary
print(f"\nTotal alerts: {alert_count}")