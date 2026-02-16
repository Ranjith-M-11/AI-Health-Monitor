import time
from medicine_guidance import show_guidance

# -----------------------------
# Time thresholds (seconds)
# -----------------------------
WATER_INTERVAL = 30      # 30 seconds
FOOD_INTERVAL = 60       # 60 seconds

session_start_time = time.time()
last_water_alert = 0
last_food_alert = 0

print("Hydration & Hunger monitoring started...")


def check_hydration_and_hunger():
    global last_water_alert, last_food_alert

    now = time.time()
    session_duration = now - session_start_time

    # -----------------------------
    # Dehydration check
    # -----------------------------
    if session_duration >= WATER_INTERVAL:
        if now - last_water_alert >= WATER_INTERVAL:
            show_guidance("dehydration")
            health_score += RISK_POINTS["dehydration"]
            play_alarm()
            last_water_time = now

    # -----------------------------
    # Hunger check
    # -----------------------------
    if session_duration >= FOOD_INTERVAL:
        if now - last_food_alert >= FOOD_INTERVAL:
            show_guidance("hunger")
            health_score += RISK_POINTS["hunger"]
            play_alarm()
            last_food_time = now


# -----------------------------
# Standalone test loop
# -----------------------------
if __name__ == "__main__":
    while True:
        check_hydration_and_hunger()
        time.sleep(10)
