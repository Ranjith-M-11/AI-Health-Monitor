import cv2
import mediapipe as mp
import numpy as np
import time
import winsound
import sounddevice as sd
import os
import csv
from datetime import datetime
from medicine_guidance import show_guidance

# =============================
# LOGGING SETUP (SAFE ADDITION)
# =============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_DIR, "..", "incident_logs")
LOG_FILE = os.path.join(LOG_DIR, "events_log.csv")

os.makedirs(LOG_DIR, exist_ok=True)

if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "event"])

def log_event(event):
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), event])

# =============================
# ALARM
# =============================
def play_alarm():
    try:
        for _ in range(2):
            winsound.Beep(1500, 400)
            time.sleep(0.1)
    except:
        pass

# =============================
# FATIGUE (EYE) LOGIC
# =============================
def eye_aspect_ratio(eye):
    A = np.linalg.norm(eye[1] - eye[5])
    B = np.linalg.norm(eye[2] - eye[4])
    C = np.linalg.norm(eye[0] - eye[3])
    return (A + B) / (2.0 * C)

EAR_THRESHOLD = 0.25
DROWSY_TIME = 2.0

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

eye_closed_start = None
fatigue_alert_sent = False

# =============================
# HYDRATION & HUNGER
# =============================
WATER_INTERVAL = 30
FOOD_INTERVAL = 60

last_water_time = time.time()
last_food_time = time.time()

# =============================
# COUGH DETECTION
# =============================
SAMPLE_RATE = 44100
DURATION = 0.5
COUGH_THRESHOLD = 0.04
COUGH_COOLDOWN = 5
COUGH_CHECK_INTERVAL = 3

last_cough_time = 0
last_cough_check = 0

def check_cough():
    global last_cough_time

    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32"
    )
    sd.wait()

    volume = np.max(np.abs(audio))
    print("Cough volume:", volume)

    if volume > COUGH_THRESHOLD:
        if time.time() - last_cough_time > COUGH_COOLDOWN:
            show_guidance("cough")
            play_alarm()
            log_event("cough")
            last_cough_time = time.time()

# =============================
# CAMERA (BACKGROUND MODE)
# =============================
cap = cv2.VideoCapture(0)
print("AI Health Monitor running (background mode)")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    now = time.time()

    # -------------------------
    # FATIGUE
    # -------------------------
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            h, w, _ = frame.shape

            left_eye = np.array([
                (int(face_landmarks.landmark[i].x * w),
                 int(face_landmarks.landmark[i].y * h)) for i in LEFT_EYE
            ])
            right_eye = np.array([
                (int(face_landmarks.landmark[i].x * w),
                 int(face_landmarks.landmark[i].y * h)) for i in RIGHT_EYE
            ])

            avg_EAR = (
                eye_aspect_ratio(left_eye) +
                eye_aspect_ratio(right_eye)
            ) / 2

            if avg_EAR < EAR_THRESHOLD:
                if eye_closed_start is None:
                    eye_closed_start = now
                elif now - eye_closed_start >= DROWSY_TIME:
                    if not fatigue_alert_sent:
                        show_guidance("fatigue")
                        play_alarm()
                        log_event("fatigue")
                        fatigue_alert_sent = True
            else:
                eye_closed_start = None
                fatigue_alert_sent = False

    # -------------------------
    # DEHYDRATION
    # -------------------------
    if now - last_water_time >= WATER_INTERVAL:
        show_guidance("dehydration")
        play_alarm()
        log_event("dehydration")
        last_water_time = now

    # -------------------------
    # HUNGER
    # -------------------------
    if now - last_food_time >= FOOD_INTERVAL:
        show_guidance("hunger")
        play_alarm()
        log_event("hunger")
        last_food_time = now

    # -------------------------
    # COUGH
    # -------------------------
    if now - last_cough_check >= COUGH_CHECK_INTERVAL:
        check_cough()
        last_cough_check = now

    cv2.waitKey(1)

cap.release()
cv2.destroyAllWindows()
