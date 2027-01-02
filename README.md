# python-for-sre

Python automation scripts for SRE and cloud operations.

## Scripts

| Day | Script | What it does |
|---|---|---|
| 1 | `hello.py` | Variables and print output to report service status |
| 2 | `alert.py` | `if/else` threshold alert logic (ALERT vs OK) |
| 3 | `server_check.py` | List of dicts + `for` loop, counts servers in ALERT |
| 4 | `log_parser.py` | Reads a real log file, prints ERROR lines |
| 5 | `log_summary.py` | Counts INFO/WARN/ERROR and writes `summary.txt` |
| 6 | `log_cli.py` | CLI tool using `argparse`: filter logs by `--file` and `--level` |
| 7 | `log_cli_safe.py` | Safe CLI with `try/except` + `logging`; clean error on missing file |
| 8 | `health_check.py` | Real CPU/memory check with `psutil`, thresholds + alert count |
| 9 | `health_check_ts.py` | Health check with timestamps + `health_report.txt` output |
| 10 | `json_check.py` | Parse `servers.json`, check CPU alerts + offline status |
| 11 | `api_check.py` | Call public API with `requests`, check status, count completed todos |
| 12 | `mock_s3.py` | Create and list S3 buckets with `boto3` against local AWS Emulator |
| 13 | `s3_objects.py` | Upload and list objects in S3 bucket with `boto3` |

## How to run

```bash
# Day 2
py alert.py

# Day 3
py server_check.py

# Day 4
py log_parser.py

# Day 5
py log_summary.py

# Day 6
py log_cli.py --file day5.log --level WARN

# Day 7
py log_cli_safe.py --file day5.log --level ERROR
py log_cli_safe.py --file does_not_exist.log

# Day 8
py health_check.py

# Day 9
py health_check_ts.py

# Day 10
py json_check.py

# Day 11
py api_check.py

# Day 12 (requires AWS Emulator running + env vars set)
py mock_s3.py
```


## Day 12 note (AWS Emulator)

Before running `mock_s3.py`, start the local AWS Emulator and set env vars:

```powershell
$env:AWS_ENDPOINT_URL = "https://127.0.0.1:9297"
$env:AWS_SHARED_CREDENTIALS_FILE = "$env:USERPROFILE\.aws\emulator\9297\emulator_credentials"
$env:AWS_CONFIG_FILE = "$env:USERPROFILE\.aws\emulator\9297\config"
$env:AWS_CA_BUNDLE = "$env:USERPROFILE\.aws\emulator\9297\ca.pem"
$env:AWS_EC2_METADATA_DISABLED = "true"
$env:AWS_DISABLE_HOST_PREFIX_INJECTION = "true"
$env:AWS_REGION = "us-east-1"
$env:AWS_DEFAULT_REGION = "us-east-1"
```

# Day 13 (requires AWS Emulator running + env vars set)
py s3_objects.py