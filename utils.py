"""
Utility functions for log analyzer
"""

from datetime import datetime


def parse_datetime(date_str):
    """
    Parse date string to datetime object.
    Expected format: YYYY-MM-DD HH:MM:SS
    """
    try:
        return datetime.fromisoformat(date_str.replace(' ', 'T'))
    except ValueError:
        raise ValueError(f"Invalid date format: {date_str}. Use YYYY-MM-DD HH:MM:SS")


def validate_severity(sev):
    """
    Validate severity level.
    """
    valid = ['INFO', 'WARNING', 'ERROR', 'DEBUG']
    if sev.upper() not in valid:
        raise ValueError(f"Invalid severity: {sev}. Valid: {', '.join(valid)}")
    return sev.upper()