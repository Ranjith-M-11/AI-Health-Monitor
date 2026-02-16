import csv
from datetime import datetime, timedelta

LOG_FILE = "../incident_logs/events_log.csv"

def analyze_yesterday():
    yesterday = (datetime.now() - timedelta(days=1)).date()

    events = {
        "fatigue": 0,
        "dehydration": 0,
        "hunger": 0,
        "cough": 0
    }

    try:
        with open(LOG_FILE, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader, None)  # skip header row

            for row in reader:
                if not row:
                    continue

                ts, etype, *_ = row

                try:
                    date = datetime.strptime(
                        ts, "%Y-%m-%d %H:%M:%S"
                    ).date()
                except ValueError:
                    continue  # skip malformed rows

                if date == yesterday and etype in events:
                    events[etype] += 1

    except FileNotFoundError:
        return None

    return events
