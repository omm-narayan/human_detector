import RPi.GPIO as GPIO
import time
import pandas as pd
import os

# --- SETTINGS ---
RADAR_PIN = 17  # change if needed
SESSION_DIR = "sessions"
SAMPLE_TIME = 10     # seconds to record per session
SAMPLE_RATE = 50     # Hz (every 20ms)

os.makedirs(SESSION_DIR, exist_ok=True)

# --- SETUP GPIO ---
GPIO.setmode(GPIO.BCM)
GPIO.setup(RADAR_PIN, GPIO.IN)

def record_session(label):
    """
    label = "human" or "nohuman"
    saves CSV in sessions/
    """
    filename = f"{SESSION_DIR}/{label}_{int(time.time())}.csv"
    data = []

    print(f"[+] Recording {label} session for {SAMPLE_TIME} sec...")
    start = time.time()

    while time.time() - start < SAMPLE_TIME:
        val = GPIO.input(RADAR_PIN)
        timestamp = time.time()
        data.append([timestamp, val])
        time.sleep(1 / SAMPLE_RATE)

    df = pd.DataFrame(data, columns=["timestamp", "value"])
    df.to_csv(filename, index=False)

    print(f"[+] Saved: {filename}")

# --- MAIN ---
if __name__ == "__main__":
    try:
        label = input("Enter label (human/nohuman): ").strip()
        record_session(label)
    finally:
        GPIO.cleanup()
