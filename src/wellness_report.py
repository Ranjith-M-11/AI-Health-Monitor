import csv
import os
from datetime import datetime, timedelta

LOG_PATH = "../incident_logs/events_log.csv"

def load_last_7_days():
    if not os.path.exists(LOG_PATH):
        print("No activity data found.")
        return []

    records = []
    seven_days_ago = datetime.now() - timedelta(days=7)

    with open(LOG_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                ts = datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M:%S")
                if ts >= seven_days_ago:
                    records.append(row)
            except:
                continue

    return records


def analyze(records):
    fatigue = cough = dehydration = 0
    night_alerts = 0

    for r in records:
        event = r["event_type"]
        hour = int(r["timestamp"].split(" ")[1].split(":")[0])

        if event == "fatigue":
            fatigue += 1
        if event == "cough":
            cough += 1
        if event == "dehydration":
            dehydration += 1
        if hour >= 22:
            night_alerts += 1

    return fatigue, cough, dehydration, night_alerts


def suggest(fatigue, cough, dehydration, night):
    print("\n🌿 7-Day Wellness Insight Report\n")

    print("Physical Health Summary:")
    print(f"• Fatigue alerts: {fatigue}")
    print(f"• Cough activity: {cough}")
    print(f"• Dehydration reminders: {dehydration}\n")

    print("Mental Health Observations:")
    if night > 2:
        print("• Frequent late-night activity suggests mental exhaustion")
    if fatigue > 3:
        print("• Physical burnout detected")
    if fatigue + cough + dehydration > 6:
        print("• Recovery gaps observed\n")

    print("🌱 Natural Recovery Suggestions:")
    print("• Walk outdoors 20–30 minutes daily")
    print("• Reduce screen time after 9 PM")
    print("• Spend time in calm or natural environments")
    print("• Connect with someone you trust")
    print("• Maintain proper sleep & hydration\n")

    print("✨ Reminder:")
    print("Healing doesn’t always need medicine.")
    print("Rest, routine, and nature are powerful.\n")


if __name__ == "__main__":
    data = load_last_7_days()
    if not data:
        print("Not enough data yet. Use the system for a few days.")
    else:
        f, c, d, n = analyze(data)
        suggest(f, c, d, n)
