import RPi.GPIO as GPIO
import time
from collections import deque

RADAR_PIN = 17
GPIO.setmode(GPIO.BCM)
GPIO.setup(RADAR_PIN, GPIO.IN)

# --- PARAMETERS ---
SAMPLE_RATE = 50           # Hz
WINDOW_TIME = 10           # seconds of history
BREATH_MIN_FREQ = 0.1      # Hz (~6 bpm)
BREATH_MAX_FREQ = 0.6      # Hz (~36 bpm)
THRESHOLD_CHANGES = 3      # minimum 3 LOW pulses in window to consider breathing

# --- HISTORY QUEUE ---
history_len = WINDOW_TIME * SAMPLE_RATE
history = deque(maxlen=history_len)

def detect_breath_rhythm(history):
    # Count LOW->HIGH or HIGH->LOW transitions
    transitions = 0
    prev = history[0]
    for val in history:
        if val != prev:
            transitions += 1
            prev = val
    # Approximate breathing frequency
    freq = transitions / (2 * WINDOW_TIME)  # divide by 2 for full cycle
    if BREATH_MIN_FREQ <= freq <= BREATH_MAX_FREQ and transitions >= THRESHOLD_CHANGES:
        return True
    return False

print("[*] Rhythm-based human detection started. Press CTRL+C to stop.")
try:
    while True:
        val = GPIO.input(RADAR_PIN)
        history.append(val)

        if len(history) == history_len:
            if detect_breath_rhythm(list(history)):
                print(">>> HUMAN DETECTED (breathing rhythm)")
            else:
                print(">>> NO HUMAN")

        time.sleep(1 / SAMPLE_RATE)

except KeyboardInterrupt:
    GPIO.cleanup()
    print("\n[!] Stopped.")
