import cv2
import serial
import time
import numpy as np

# ---------------------- RFID SERIAL SETUP ----------------------
SERIAL_PORT = "COM4"  # Confirmed port
BAUD_RATE = 115200    # Must match your ESP8266 code

try:
    arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)
    print("✔ Connected to RFID Reader!")
except Exception as e:
    print("❌ ERROR: Could not connect to RFID reader")
    print(e)
    exit()

# ---------------------- FACE RECOGNITION SETUP ----------------------
model = cv2.face.LBPHFaceRecognizer_create()
model.read("face_model.yml")  # Load trained model

label_map = {0: "Ayush"}  # Add more users later

face_classifier = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# ---------------------- FACE VERIFICATION FUNCTION ----------------------
def start_face_verification(expected_name):
    print(f"🔍 Face Verification for: {expected_name}")
    cap = cv2.VideoCapture(0)

    VERIFIED = False
    start_time = time.time()

    while True:
        ret, frame = cap.read()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_classifier.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            face = gray[y:y+h, x:x+w]
            face = cv2.resize(face, (200, 200))

            label, confidence = model.predict(face)
            name = label_map.get(label, "Unknown")

            print(f"Detected: {name}, Confidence: {round(confidence,2)}")

            if confidence < 60 and name == expected_name:
                VERIFIED = True
                break

        if VERIFIED or time.time() - start_time > 8:
            break

        cv2.imshow("Face Recognition", frame)
        if cv2.waitKey(1) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    return VERIFIED

# ---------------------- MAIN LOOP ----------------------
print("\n--- SYSTEM READY ---")
print("Waiting for RFID card...\n")

while True:
    if arduino.in_waiting > 0:
        line = arduino.readline().decode(errors='ignore').strip()
        print("RAW:", line)

        # Only trigger when the correct line is received:
        if line.startswith("Stored Name:"):
            name = line.replace("Stored Name:", "").strip()
            print(f"🆔 RFID Name Detected = {name}")

            # If name is valid → start face recognition
            if name in label_map.values():
                print("✔ Valid User. Starting face verification...")
                face_ok = start_face_verification(name)

                if face_ok:
                    print("\n✔ ACCESS GRANTED!\n")
                else:
                    print("\n❌ ACCESS DENIED!\n")

                # Clear serial data to prevent re-trigger
                arduino.reset_input_buffer()
                print("\nWaiting for next RFID...\n")

            else:
                print("❌ Unknown User – Access Denied!")
                arduino.reset_input_buffer()
