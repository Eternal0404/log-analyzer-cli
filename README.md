# Log Analyzer CLI

A Python CLI tool for analyzing large log files locally. Supports filtering, summarizing, and exporting logs efficiently.

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/Eternal0404/log-analyzer-cli.git
   cd log-analyzer-cli
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

### Analyze Logs
Filter and display logs based on criteria.

```
python cli.py analyze logfile.log --severity ERROR --start-date "2023-10-01 00:00:00" --keyword "failed"
python cli.py analyze logfile.log --regex "error.*connection" --verbose
```

Options:
- `--severity`: Filter by severity (INFO, WARNING, ERROR, DEBUG)
- `--start-date`: Start date (YYYY-MM-DD HH:MM:SS)
- `--end-date`: End date (YYYY-MM-DD HH:MM:SS)
- `--keyword`: Keyword in message
- `--regex`: Regex pattern in message
- `--verbose`: Show progress and total count

### Summarize Logs
Get counts and top messages.

```
python cli.py summary logfile.log
python cli.py summary logfile.log --detailed
```

Options:
- `--detailed`: Include unique messages, time range, avg logs per hour

### Export Logs
Export filtered logs to CSV or JSON.

```
python cli.py export logfile.log --format csv
python cli.py export logfile.log --format json --output custom.json --severity ERROR
```

Options:
- `--format`: csv or json (required)
- `--output`: Output file path (default: <file>.<format>)
- Same filters as analyze

## Log Format
Expected log format: `[timestamp] severity: message`

Example:
```
[2023-10-01 12:00:00] INFO: Application started
[2023-10-01 12:05:00] ERROR: Connection failed
```

## Requirements
- Python 3.6+
- Dependencies: argparse (built-in)