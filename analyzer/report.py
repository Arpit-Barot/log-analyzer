# report.py
# This module generates a JSON report from analysis results.

import json

def generate_report(summary, repeated_errors, output_file):
    """
    Generate JSON report with summary and repeated errors.
    
    Args:
        summary (dict): Log level counts
        repeated_errors (dict): Messages that occur more than once
        output_file (str): File path to save the report
    """
    # Combine data into a dictionary
    report_data = {
        "summary": summary,
        "repeated_errors": repeated_errors
    }

    # Write the dictionary as a JSON file
    with open(output_file, "w") as f:
        json.dump(report_data, f, indent=4)  # Pretty JSON with 4-space indentation
