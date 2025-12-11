#!/usr/bin/env python3
"""
Log Analyzer CLI - Main entry point
"""

import argparse
import sys
from core import filter_logs, summarize_logs, export_logs
from utils import parse_datetime, validate_severity


def main():
    parser = argparse.ArgumentParser(description='Log Analyzer CLI')
    parser.add_argument('--verbose', action='store_true', help='Verbose output')

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', help='Filter and display logs')
    analyze_parser.add_argument('file', help='Log file path')
    analyze_parser.add_argument('--severity', help='Filter by severity (INFO, WARNING, ERROR, DEBUG)')
    analyze_parser.add_argument('--start-date', help='Start date (YYYY-MM-DD HH:MM:SS)')
    analyze_parser.add_argument('--end-date', help='End date (YYYY-MM-DD HH:MM:SS)')
    analyze_parser.add_argument('--keyword', help='Keyword in message')
    analyze_parser.add_argument('--regex', help='Regex pattern in message')

    # Summary command
    summary_parser = subparsers.add_parser('summary', help='Summarize logs')
    summary_parser.add_argument('file', help='Log file path')
    summary_parser.add_argument('--detailed', action='store_true', help='Include detailed statistics')

    # Export command
    export_parser = subparsers.add_parser('export', help='Export logs to file')
    export_parser.add_argument('file', help='Log file path')
    export_parser.add_argument('--format', choices=['csv', 'json'], required=True, help='Export format')
    export_parser.add_argument('--output', help='Output file path (default: <file>.<format>)')
    export_parser.add_argument('--severity', help='Filter by severity')
    export_parser.add_argument('--start-date', help='Start date')
    export_parser.add_argument('--end-date', help='End date')
    export_parser.add_argument('--keyword', help='Keyword')
    export_parser.add_argument('--regex', help='Regex')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    try:
        if args.command == 'analyze':
            filters = {}
            if args.severity:
                filters['severity'] = validate_severity(args.severity)
            if args.start_date:
                filters['start_date'] = parse_datetime(args.start_date)
            if args.end_date:
                filters['end_date'] = parse_datetime(args.end_date)
            if args.keyword:
                filters['keyword'] = args.keyword
            if args.regex:
                filters['regex'] = args.regex

            count = 0
            for entry in filter_logs(args.file, filters):
                print(f"[{entry['timestamp']}] {entry['severity']}: {entry['message']}")
                count += 1
                if args.verbose and count % 1000 == 0:
                    print(f"Processed {count} lines...", file=sys.stderr)
            if args.verbose:
                print(f"Total matching lines: {count}", file=sys.stderr)

        elif args.command == 'summary':
            summary = summarize_logs(args.file, args.detailed)
            print("Severity Counts:")
            for sev, cnt in summary['severity_counts'].items():
                print(f"  {sev}: {cnt}")
            print("\nTop Messages:")
            for msg, cnt in summary['top_messages']:
                print(f"  {cnt}: {msg}")
            if args.detailed:
                print(f"\nUnique Messages: {summary.get('unique_messages', 0)}")
                print(f"Time Range: {summary.get('time_range', 'N/A')}")
                print(f"Avg Logs per Hour: {summary.get('avg_logs_per_hour', 0)}")

        elif args.command == 'export':
            filters = {}
            if args.severity:
                filters['severity'] = validate_severity(args.severity)
            if args.start_date:
                filters['start_date'] = parse_datetime(args.start_date)
            if args.end_date:
                filters['end_date'] = parse_datetime(args.end_date)
            if args.keyword:
                filters['keyword'] = args.keyword
            if args.regex:
                filters['regex'] = args.regex

            output_path = args.output or f"{args.file}.{args.format}"
            export_logs(args.file, args.format, output_path, filters)
            print(f"Exported to {output_path}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()