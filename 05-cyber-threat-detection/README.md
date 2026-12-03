# Cybersecurity Threat Detection
A beginner-friendly log analyzer that flags suspicious authentication and network events using explainable rules. Includes a sample CSV and produces a severity-ranked report.

## Run
`python detector.py sample_events.csv`
Input CSV columns: timestamp, source_ip, event, failed_attempts, bytes_sent. This is a demonstrator, not a production IDS. Validate alerts and tune thresholds for your environment.
