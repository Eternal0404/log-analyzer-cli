"""
Core logic for log analysis
"""

import re
from collections import Counter
from datetime import datetime
from utils import parse_datetime, validate_severity


def parse_log_line(line):
    """
    Parse a single log line into a dictionary.
    Expected format: [timestamp] severity: message
    """
    pattern = r'^\[([^\]]+)\]\s+(\w+):\s*(.*)$'
    match = re.match(pattern, line.strip())
    if not match:
        return None
    ts_str, sev, msg = match.groups()
    try:
        ts = datetime.fromisoformat(ts_str.replace(' ', 'T'))
    except ValueError:
        return None
    return {'timestamp': ts, 'severity': sev.upper(), 'message': msg}


def filter_logs(file_path, filters):
    """
    Generator that yields filtered log entries.
    Filters: severity, start_date, end_date, keyword, regex
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            entry = parse_log_line(line)
            if not entry:
                continue
            if 'severity' in filters and entry['severity'] != filters['severity']:
                continue
            if 'start_date' in filters and entry['timestamp'] < filters['start_date']:
                continue
            if 'end_date' in filters and entry['timestamp'] > filters['end_date']:
                continue
            if 'keyword' in filters and filters['keyword'].lower() not in entry['message'].lower():
                continue
            if 'regex' in filters and not re.search(filters['regex'], entry['message'], re.IGNORECASE):
                continue
            yield entry


def summarize_logs(file_path, detailed=False):
    """
    Summarize logs: severity counts, top messages, optional detailed stats.
    """
    counts = Counter()
    messages = Counter()
    timestamps = []
    for entry in filter_logs(file_path, {}):
        counts[entry['severity']] += 1
        messages[entry['message']] += 1
        timestamps.append(entry['timestamp'])

    summary = {
        'severity_counts': dict(counts),
        'top_messages': messages.most_common(10)
    }

    if detailed and timestamps:
        start = min(timestamps)
        end = max(timestamps)
        total_hours = (end - start).total_seconds() / 3600
        avg_per_hour = len(timestamps) / total_hours if total_hours > 0 else 0
        summary.update({
            'unique_messages': len(messages),
            'time_range': f"{start.isoformat()} to {end.isoformat()}",
            'avg_logs_per_hour': round(avg_per_hour, 2)
        })

    return summary


def export_logs(file_path, format_type, output_path, filters={}):
    """
    Export filtered logs to CSV or JSON.
    """
    entries = list(filter_logs(file_path, filters))
    if format_type == 'csv':
        import csv
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['timestamp', 'severity', 'message'])
            writer.writeheader()
            for entry in entries:
                writer.writerow({
                    'timestamp': entry['timestamp'].isoformat(),
                    'severity': entry['severity'],
                    'message': entry['message']
                })
    elif format_type == 'json':
        import json
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump([{
                'timestamp': entry['timestamp'].isoformat(),
                'severity': entry['severity'],
                'message': entry['message']
            } for entry in entries], f, indent=2)