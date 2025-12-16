# parser.py
# This module parses individual log lines into structured dictionaries.

def parse_log_line(line):
    """
    Parse a single log line into a dictionary.
    Expected format: YYYY-MM-DD HH:MM:SS LEVEL Message
    
    Args:
        line (str): One line from the log file
    
    Returns:
        dict: Parsed log with keys 'timestamp', 'level', 'message'
        None: If line format is invalid
    """
    # Split line into 4 parts: date, time, level, message
    parts = line.split(" ", 3)  # max 4 parts, so message can contain spaces

    # If there are fewer than 4 parts, the line is invalid
    if len(parts) < 4:
        return None

    date, time, level, message = parts

    return {
        "timestamp": f"{date} {time}",  # Combine date and time
        "level": level,                  # Log level (INFO, ERROR, etc.)
        "message": message               # Log message text
    }
