# Filter log lines by level from the command line.

import argparse
import os

# Set up CLI flags
parser = argparse.ArgumentParser(description="Filter logs by level")
parser.add_argument("--file", required=True, help="Path to log file")
parser.add_argument("--level", default="ERROR", help="Log level to filter (ERROR, WARN, INFO)")

args = parser.parse_args()

# Fail cleanly if file does not exist
if not os.path.exists(args.file):
    print(f"Error: file {args.file} not found")
    exit(1)

count = 0

# Read file line by line and print matching lines
with open(args.file, "r") as f:
    for line in f:
        if args.level in line:
            print(line.strip())
            count += 1

# Final summary
print(f"Total {args.level} lines: {count}")