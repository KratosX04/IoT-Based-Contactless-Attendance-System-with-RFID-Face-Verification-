import cv2
import os

name = input("Enter name to create face dataset: ")
folder_path = f"dataset/{name}"

os.makedirs(folder_path, exist_ok=True)

cap = cv2.VideoCapture(0)
face_classifier = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_classifier.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1
        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (400, 400))
        cv2.imwrite(f"{folder_path}/{count}.jpg", face)

        cv2.putText(frame, f"Saving {count}", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    cv2.imshow("Capturing Faces", frame)
    if cv2.waitKey(1) == ord('q') or count >= 200:
        break

cap.release()
cv2.destroyAllWindows()
print("Face dataset created successfully!")

