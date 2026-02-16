import cv2
import mediapipe as mp
import numpy as np
import time
import winsound
from plyer import notification
from medicine_guidance import show_guidance

# -----------------------------
# Alarm sound
# -----------------------------
def play_alarm():
    try:
        for _ in range(3):
            winsound.Beep(1500, 500)
            time.sleep(0.1)
    except:
        pass

# -----------------------------
# Eye Aspect Ratio calculation
# -----------------------------
def eye_aspect_ratio(eye):
    A = np.linalg.norm(eye[1] - eye[5])
    B = np.linalg.norm(eye[2] - eye[4])
    C = np.linalg.norm(eye[0] - eye[3])
    return (A + B) / (2.0 * C)

# -----------------------------
# Thresholds
# -----------------------------
EAR_THRESHOLD = 0.25
DROWSY_TIME = 2.0  # seconds

# -----------------------------
# MediaPipe Setup
# -----------------------------
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

cap = cv2.VideoCapture(0)

eye_closed_start = None
alert_sent = False

print("Fatigue detection started... Press Q to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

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

            left_EAR = eye_aspect_ratio(left_eye)
            right_EAR = eye_aspect_ratio(right_eye)
            avg_EAR = (left_EAR + right_EAR) / 2

            if avg_EAR < EAR_THRESHOLD:
                if eye_closed_start is None:
                    eye_closed_start = time.time()

                elif time.time() - eye_closed_start >= DROWSY_TIME:
                    cv2.putText(
                        frame,
                        "DROWSINESS DETECTED",
                        (50, 100),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 0, 255),
                        3
                    )

                    if not fatigue_alert_sent:
                        show_guidance("fatigue")
                        health_score += RISK_POINTS["fatigue"]
                        play_alarm()
                        fatigue_alert_sent = True

            else:
                eye_closed_start = None
                alert_sent = False

    cv2.imshow("AI Health Monitor - Fatigue Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
