with open("sample.log", "r") as file:
    lines = file.readlines()

error_count = 0

for line in lines:
        if "ERROR" in line:
            print(line.strip())
            error_count += 1
print(f"Total errors found: {error_count}")
