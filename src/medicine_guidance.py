from plyer import notification
import ctypes
import winsound
import time
from plyer import notification
# -----------------------------
# Medicine & Health Guidance DB
# -----------------------------

GUIDANCE = {
    "fatigue": {
        "title": "Fatigue Alert",
        "advice": "You appear fatigued. Take proper rest and avoid continuous work.",
        "food_timing": "Have light food and hydrate yourself.",
        "advantages": "Improves focus, prevents burnout.",
        "disadvantages": "Ignoring fatigue may cause health issues."
    },

    "dehydration": {
        "title": "Dehydration Alert",
        "advice": "You may be dehydrated. Drink water immediately.",
        "food_timing": "Drink water slowly, avoid cold drinks.",
        "advantages": "Improves body function.",
        "disadvantages": "Severe dehydration can cause dizziness."
    },

   "hunger": {
        "title": "Hunger Alert",
    	"advice": "You may need food. Long gaps without eating reduce energy levels.",
    	"food_timing": "Eat light food first. Avoid junk food.",
    	"advantages": "Maintains glucose levels and focus.",
    	"disadvantages": "Ignoring hunger may cause weakness or acidity."
    },

    "cough": {
        "title": "Cough Alert",
        "advice": "Frequent coughing detected. Avoid cold exposure.",
        "food_timing": "Drink warm fluids.",
        "advantages": "Early care prevents infection.",
        "disadvantages": "Ignoring cough can worsen condition."
    }
}

DISCLAIMER = (
    "This is an AI-based advisory system and not a replacement "
    "for professional medical consultation."
)
def play_alarm():
    try:
        for _ in range(3):
            winsound.Beep(1500, 400)
            time.sleep(0.1)
    except:
        pass


def permanent_popup(title, message):
    ctypes.windll.user32.MessageBoxW(
        0,
        message,
        title,
        0x40  # Information icon
    )

def show_guidance(condition):
    if condition not in GUIDANCE:
        return

    data = GUIDANCE[condition]

    # Short toast notification (Windows limit safe)
    short_message = (
        f"{data['advice']}\n"
        f"{data['food_timing']}\n"
        "Check popup for details."
    )

    # 1️⃣ Toast notification
    notification.notify(
        title=data["title"],
        message=short_message,
        timeout=10
    )

    # 2️⃣ Alarm sound
    play_alarm()

    # 3️⃣ Permanent popup (stays until OK)
    full_message = (
        f"{data['advice']}\n\n"
        f"{data['food_timing']}\n\n"
        f"Advantages: {data['advantages']}\n"
        f"Disadvantages: {data['disadvantages']}\n\n"
        f"{DISCLAIMER}"
    )

    permanent_popup(data["title"], full_message)

    # 4️⃣ Console log (for record)
    print("\n================ HEALTH GUIDANCE ================")
    print("Condition :", condition.upper())
    print(full_message)
    print("================================================\n")
