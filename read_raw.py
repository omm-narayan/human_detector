import RPi.GPIO as GPIO
import time

RADAR_PIN = 17

GPIO.setmode(GPIO.BCM)
GPIO.setup(RADAR_PIN, GPIO.IN)

print("Reading raw values... Press CTRL+C to stop.")
try:
    while True:
        print(GPIO.input(RADAR_PIN))
        time.sleep(0.02)
except KeyboardInterrupt:
    GPIO.cleanup()
