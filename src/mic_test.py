import sounddevice as sd
import numpy as np

SAMPLE_RATE = 44100
DURATION = 2

print("Speak loudly / clap...")

audio = sd.rec(int(SAMPLE_RATE * DURATION), samplerate=SAMPLE_RATE, channels=1)
sd.wait()

print("Max amplitude:", np.max(np.abs(audio)))
