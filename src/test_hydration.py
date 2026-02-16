import time
from hydration_logic import check_hydration_and_food

print("Hydration & Hunger monitoring started...")

while True:
    check_hydration_and_food()
    time.sleep(5)
