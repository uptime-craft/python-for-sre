# Safe CLI: filter logs by level with try/except + logging

import argparse
import logging

# Log format: "LEVEL: message" (e.g., INFO: Reading day5.log)
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

# Set up CLI flags
parser = argparse.ArgumentParser(description="Filter logs by level (safe)")
parser.add_argument("--file", required=True, help="Path to log file")
parser.add_argument("--level", default="ERROR", help="Level to filter")

args = parser.parse_args()

count = 0

try:
    # Open and read the log file safely
    with open(args.file, "r") as f:
        logging.info(f"Reading {args.file}, filtering by {args.level}")

        for line in f:
            if args.level in line:
                print(line.strip())
                count += 1

except FileNotFoundError:
    # Missing file: fail cleanly instead of traceback
    logging.error(f"File not found: {args.file}")
    exit(1)

except PermissionError:
    # Unreadable file: fail cleanly instead of traceback
    logging.error(f"No permission to read: {args.file}")
    exit(1)

# Final summary (only runs if no exception)
logging.info(f"Total {args.level} lines: {count}")