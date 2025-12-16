# analyzer.py
# This module analyzes parsed log entries for summaries and repeated errors.

from collections import Counter

def analyze_logs(parsed_logs):
    """
    Analyze parsed logs to get log level summary and repeated error messages.
    
    Args:
        parsed_logs (list): List of parsed log dictionaries
    
    Returns:
        tuple: (summary_dict, repeated_errors_dict)
            summary_dict: Counts of each log level
            repeated_errors_dict: Error messages that occur more than once
    """
    # Count occurrences of each log level
    levels = [entry["level"] for entry in parsed_logs]
    summary = dict(Counter(levels))

    # Count repeated messages
    messages = [entry["message"] for entry in parsed_logs]
    message_counts = dict(Counter(messages))

    # Keep only messages that occur more than once
    repeated_errors = {msg: count for msg, count in message_counts.items() if count > 1}

    return summary, repeated_errors
