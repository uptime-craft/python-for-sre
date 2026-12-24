with open("day5.log", "r") as file:
    lines = file.readlines()

error_count = 0
info_count =0
warn_count = 0


for line in lines:
        if "INFO" in line:
            info_count += 1
        elif "WARN" in line:
             warn_count +=1
        elif "ERROR" in line:
             error_count +=1

total = info_count+error_count+warn_count

print(f"INFO: {info_count}")
print(f"WARN: {warn_count}")
print(f"ERROR: {error_count}")
print(f"Total lines: {total}")

with open("summary.txt", "w") as out:
    out.write(f"INFO: {info_count}\n")
    out.write(f"WARN: {warn_count}\n")
    out.write(f"ERROR: {error_count}\n")
    out.write(f"Total lines: {info_count + warn_count + error_count}\n")