import csv
from pathlib import Path


def save_metrics(records, filepath):
    try:
        # Create a formatted dictionary without modifying original data
        formatted_records = {}

        for metric_name, value in records.items():
            if value is None:
                value = "N/A"

            formatted_records[metric_name] = value

        # Derive headers dynamically
        headers = list(formatted_records.keys())

        # Check existing CSV schema
        if Path(filepath).exists() and Path(filepath).stat().st_size > 0:
            with open(filepath, "r", newline="") as csvfile:
                reader = csv.reader(csvfile, delimiter="|")
                existing_headers = next(reader, [])

                if existing_headers != headers:
                    return "Failed to store records: CSV schema mismatch."

        # Append monitoring record
        with open(filepath, "a", newline="") as csvfile:

            writer = csv.DictWriter(
                csvfile,
                fieldnames=headers,
                delimiter="|"
            )

            # Write header only if the file is empty
            if csvfile.tell() == 0:
                writer.writeheader()

            writer.writerow(formatted_records)

        return None

    except OSError as e:
        return f"Failed to store records: {e}"