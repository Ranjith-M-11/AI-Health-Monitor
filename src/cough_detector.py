import sounddevice as sd
import numpy as np
import time
import winsound
from plyer import notification

# -------------------------
# Audio Config
# -------------------------
SAMPLE_RATE = 44100
DURATION = 0.8           # seconds
COUGH_THRESHOLD = 0.35   # PERFECT for your mic
COOLDOWN = 10            # seconds

last_alert = 0

def play_alarm():
    for _ in range(3):
        winsound.Beep(1600, 400)
        time.sleep(0.1)

print("🎤 Cough detection running...")
print("Cough loudly or clear your throat to test")

while True:
    audio = sd.rec(
        int(SAMPLE_RATE * DURATION),
        samplerate=SAMPLE_RATE,
        channels=1
    )
    sd.wait()

    volume = np.max(np.abs(audio))
    print("Volume:", round(volume, 3))

    if volume > COUGH_THRESHOLD:
        now = time.time()
        if now - last_alert > COOLDOWN:
            notification.notify(
                title="Health Alert",
                message="Cough detected. If persistent, please take rest or consult doctor.",
                timeout=5
            )
            play_alarm()
            last_alert = now
