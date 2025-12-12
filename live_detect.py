import RPi.GPIO as GPIO
import time
import numpy as np
import joblib
import pandas as pd

RADAR_PIN = 17
MODEL_PATH = "models/human_detector.pkl"

SAMPLE_TIME = 2
SAMPLE_RATE = 50

model = joblib.load(MODEL_PATH)

GPIO.setmode(GPIO.BCM)
GPIO.setup(RADAR_PIN, GPIO.IN)

def extract_features(values):
    values = np.array(values)
    mean_val = np.mean(values)
    std_val = np.std(values)
    min_val = np.min(values)
    max_val = np.max(values)
    transitions = np.sum(np.abs(np.diff(values)))
    return [mean_val, std_val, min_val, max_val, transitions]

try:
    print("[*] Live detection started... Press CTRL+C to stop.")
    while True:
        samples = []
        start = time.time()

        while time.time() - start < SAMPLE_TIME:
            samples.append(GPIO.input(RADAR_PIN))
            time.sleep(1 / SAMPLE_RATE)

        features = extract_features(samples)

        # FIXED — create DataFrame with feature names
        feature_names = ["mean", "std", "min", "max", "transitions"]
        df = pd.DataFrame([features], columns=feature_names)

        pred = model.predict(df)[0]

        if pred == 1:
            print(">>> HUMAN DETECTED")
        else:
            print(">>> NO HUMAN")

except KeyboardInterrupt:
    GPIO.cleanup()
    print("\n[!] Stopped.")
