import cv2
import numpy as np

model = cv2.face.LBPHFaceRecognizer_create()
model.read("face_model.yml")
label_map = {0: 'Aaradhya', 1: 'Ayush'}  # Update when adding new users

face_classifier = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

cap = cv2.VideoCapture(0)
confidence_threshold = 50

matched = False

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_classifier.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face = cv2.resize(gray[y:y+h, x:x+w], (200, 200))
        label, confidence = model.predict(face)
        name = label_map.get(label, "Unknown")

        print("\n--- FACE RECOGNITION RESULT ---")
        print(f"Label Recognized  : {label}")
        print(f"Name Recognized   : {name}")
        print(f"Confidence Value  : {round(confidence,2)}")
        print("---------------------------------\n")

        if confidence < confidence_threshold:
            matched = True
            print(f"✔ Face Matched: {name}")
            break

        cv2.putText(frame, f"{name} {round(confidence,2)}%", (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,0,255), 2)

    if matched:
        break

    cv2.imshow("Face Recognition Test", frame)
    if cv2.waitKey(1) == ord("q"):
        break
