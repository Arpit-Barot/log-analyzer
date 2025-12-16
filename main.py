# main.py
# Entry point for Log Analyzer project

from analyzer.parser import parse_log_line
from analyzer.analyzer import analyze_logs
from analyzer.report import generate_report

from datetime import datetime  # For timestamped output files
import os                      # To create folders if not exist

# ------------------------
# CONFIGURATION
# ------------------------

LOG_FILE = "logs/sample.log"  # Input log file
OUTPUT_FOLDER = "output"      # Folder to store JSON reports

# Ensure output folder exists
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Create a timestamped output file
OUTPUT_FILE = os.path.join(OUTPUT_FOLDER, f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")

# ------------------------
# MAIN FUNCTION
# ------------------------

def main():
    """
    Steps:
        1. Read log file line by line
        2. Parse each line using parser.py
        3. Analyze logs using analyzer.py
        4. Generate JSON report using report.py
    """

    parsed_logs = []

    # Open log file and parse each line
    try:
        with open(LOG_FILE, "r") as file:
            for line in file:
                line = line.strip()  # Remove leading/trailing whitespace
                if not line:
                    continue  # Skip empty lines

                parsed = parse_log_line(line)
                if parsed:
                    parsed_logs.append(parsed)
                # Invalid lines are silently skipped

    except FileNotFoundError:
        print(f"[ERROR] Log file not found: {LOG_FILE}")
        return

    # Exit if no valid log lines were parsed
    if not parsed_logs:
        print("[WARNING] No valid log lines found. Exiting.")
        return

    # Analyze logs
    summary, repeated_errors = analyze_logs(parsed_logs)

    # Sort summary by count (most frequent first)
    sorted_summary = dict(sorted(summary.items(), key=lambda x: x[1], reverse=True))

    # Generate JSON report
    generate_report(sorted_summary, repeated_errors, OUTPUT_FILE)

    # Success message
    print(f"[SUCCESS] Log analysis completed. JSON report generated: {OUTPUT_FILE}")

# ------------------------
# EXECUTION
# ------------------------
if __name__ == "__main__":
    main()
